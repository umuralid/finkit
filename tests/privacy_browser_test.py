"""Native mode: serve package via HTTP localhost and set FINKIT_URL. Inline mode is a UI test with an in-memory vault adapter, not a native IndexedDB test."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,re,json,base64,secrets,hashlib,uuid
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
ROOT=Path(__file__).resolve().parent.parent
INLINE=os.getenv('FINKIT_INLINE')=='1'; URL=os.getenv('FINKIT_URL','http://127.0.0.1:8765/'); OUT=Path(os.getenv('FINKIT_PREVIEW_DIR','/mnt/data'))
PW='test passphrase 12345'; PW2='second passphrase 67890'; marker='Private salary fixture'; legacy={'transactions':[{'id':'legacy-1','type':'income','name':marker,'category':'Salary','date':__import__('datetime').date.today().isoformat(),'amount':75000}],'assets':[],'budgets':[],'goals':[],'favorites':[],'theme':'system','lang':'en','region':'IN','currency':'INR','calcCurrency':'INR','allRegions':False}
def context_loader(ctx, legacy_data=None):
 # Separate in-memory test store per browser profile; use real AES-GCM in the test adapter.
 store={'record':None,'local':{'finkit-v1-private':json.dumps(legacy_data)} if legacy_data else {}}; keys={}
 b64=lambda b:base64.b64encode(b).decode(); un64=lambda x:base64.b64decode(x,validate=True)
 def key(pw,salt):return hashlib.pbkdf2_hmac('sha256',pw.encode(),un64(salt),600000,32)
 def session(k,salt): token=uuid.uuid4().hex;keys[token]=k;return {'token':token,'salt':salt}
 def call(op,args):
  try:
   if op=='read':return {'ok':True,'value':store['record']}
   if op=='write':
    envelope,expected=args;current=store['record'];actual=current['revision'] if current else None
    if actual!=expected:raise ValueError('Vault changed in another tab')
    revision=uuid.uuid4().hex;store['record']={'revision':revision,'envelope':envelope};return {'ok':True,'value':revision}
   if op=='newKey':
    pw=args[0];assert len(pw)>=12;salt=b64(secrets.token_bytes(16));value=session(key(pw,salt),salt)
   elif op=='seal':
    ss,state=args;iv=secrets.token_bytes(12);cipher=AESGCM(keys[ss['token']]).encrypt(iv,json.dumps(state).encode(),b'FinKit vault envelope v1');value={'format':'finkit-vault','version':1,'kdf':'PBKDF2-SHA256','iterations':600000,'cipher':'AES-256-GCM','salt':ss['salt'],'iv':b64(iv),'data':b64(cipher)}
   elif op=='open':
    e,pw=args;k=key(pw,e['salt']);raw=AESGCM(k).decrypt(un64(e['iv']),un64(e['data']),b'FinKit vault envelope v1');value={'session':session(k,e['salt']),'state':json.loads(raw)}
   elif op=='local':
    action,k,*v=args
    if action=='get':value=store['local'].get(k)
    elif action=='set':store['local'][k]=v[0];value=None
    else:store['local'].pop(k,None);value=None
   else:raise ValueError('unknown operation')
   return {'ok':True,'value':value}
  except Exception:return {'ok':False,'error':'Incorrect password or damaged encrypted file' if op=='open' else 'Test adapter operation failed'}
 if INLINE:ctx.expose_function('__testVault',call)
 def load(pg,first=False):
  if not INLINE:
   pg.goto(URL)
   if first and legacy_data:pg.evaluate('(v)=>localStorage.setItem("finkit-v1-private",JSON.stringify(v))',legacy_data);pg.reload()
   return
  html=(ROOT/'index.html').read_text();html=re.sub(r'<script defer src="[^"]+"></script>|<link[^>]+>|<meta http-equiv="Content-Security-Policy"[^>]+>','',html);pg.set_content(html);pg.add_style_tag(content=(ROOT/'style.css').read_text());pg.evaluate('''(raw)=>{Object.defineProperty(window,'isSecureContext',{value:true,configurable:true});Object.defineProperty(crypto,'subtle',{value:{},configurable:true});let m=new Map(Object.entries(raw));Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}});window.__legacyMap=m;window.FinVault={check:e=>{if(e.format!=='finkit-vault')throw Error('bad format')},...Object.fromEntries(['newKey','seal','open','read','write'].map(k=>[k,async(...args)=>{let r=await __testVault(k,args);if(!r.ok)throw Error(r.error);return r.value}]))}}''',store['local']);pg.add_script_tag(content=(ROOT/'engine.js').read_text());pg.add_script_tag(content=(ROOT/'smart-core.js').read_text());pg.add_script_tag(content=(ROOT/'app.js').read_text());pg.add_script_tag(content=(ROOT/'smart-import.js').read_text());pg.add_script_tag(content=(ROOT/'smart-ui.js').read_text());pg.add_script_tag(content=(ROOT/'privacy.js').read_text())
 def reload(pg):
  if INLINE:
   store['local']=pg.evaluate('Object.fromEntries(window.__legacyMap)');pg.close();pg=ctx.new_page();load(pg)
  else:pg.reload()
  return pg
 return load,reload,store

def unlock(pg,pw,create=False):
 pg.locator('#vaultPassword').fill(pw)
 if create:pg.locator('#vaultConfirm').fill(pw)
 pg.locator('#vaultForm button').click();pg.locator('#vaultGate').wait_for(state='hidden',timeout=15000)
def nav(pg,k):pg.locator(f'#nav [data-page="{k}"]').click()
def wait_saved(pg):pg.wait_for_function('!vaultDirty && !vaultBusy')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage']);c=b.new_context(viewport={'width':1440,'height':1000},accept_downloads=True,locale='en-IN');load,reload,store=context_loader(c,legacy);pg=c.new_page();errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));load(pg,True)
 pg.locator('#vaultConfirm').wait_for();pg.screenshot(path=str(OUT/'finkit-v4-vault.png'));unlock(pg,PW,True);assert marker in pg.locator('#screen').inner_text();assert pg.evaluate('localStorage.getItem(KEY)') is None;print('PASS legacy migration and removal of old plaintext storage')
 raw=pg.evaluate('FinVault.read()');assert marker not in json.dumps(raw);assert raw['envelope']['cipher']=='AES-256-GCM';print('PASS encrypted record persisted (adapter in inline mode)')
 pg.locator('[data-action="add:transactions"]').first.click();f=pg.locator('#recordForm');f.locator('[name="name"]').fill('Private grocery fixture');f.locator('[name="amount"]').fill('1250');f.locator('[type=submit]').click();pg.locator('#modal').wait_for(state='hidden');wait_saved(pg);assert 'Private grocery fixture' in pg.locator('#screen').inner_text();print('PASS record entry and save')
 def record(k,fields):
  pg.locator(f'[data-action="add:{k}"]').first.click();f=pg.locator('#recordForm')
  for name,value in fields.items():
   el=f.locator(f'[name="{name}"]');el.select_option(str(value)) if el.evaluate('(e)=>e.tagName')=='SELECT' else el.fill(str(value))
  f.locator('[type=submit]').click();pg.locator('#modal').wait_for(state='hidden');wait_saved(pg)
 nav(pg,'portfolio');record('assets',{'type':'asset','name':'Sample mutual fund','category':'Mutual fund','value':345250,'cost':300000});record('assets',{'type':'liability','name':'Sample loan','category':'Personal loan','value':100000,'cost':0});assert '₹2,45,250' in pg.locator('#screen').inner_text()
 nav(pg,'budgets');record('budgets',{'category':'Food','limit':15000});assert '₹15,000' in pg.locator('#screen').inner_text()
 nav(pg,'goals');record('goals',{'name':'Emergency fund fixture','target':300000,'saved':120000,'date':pg.evaluate('today()')});assert '40%' in pg.locator('#screen').inner_text();print('PASS retained portfolio, budgets and savings goals')
 nav(pg,'settings');pg.locator('#region').select_option('US');wait_saved(pg);assert pg.locator('#currency').input_value()=='INR';assert pg.locator('#calcCurrency').input_value()=='USD';pg.locator('#region').select_option('IN');wait_saved(pg);pg.locator('#appearance').select_option('dark');wait_saved(pg);assert pg.locator('body').get_attribute('data-theme')=='dark';pg.locator('#language').select_option('ta');wait_saved(pg);assert pg.locator('html').get_attribute('lang')=='ta';pg.locator('#language').select_option('hi');wait_saved(pg);assert pg.locator('html').get_attribute('lang')=='hi';pg.locator('#language').select_option('en');wait_saved(pg);pg.locator('#appearance').select_option('light');wait_saved(pg);print('PASS region, ledger currency, language and theme regression')

 nav(pg,'settings');pg.locator('#storageInfo').scroll_into_view_if_needed();pg.screenshot(path=str(OUT/'finkit-v4-privacy-settings.png'));with_backup=pg.expect_download();
 with with_backup as dl:pg.locator('[data-action="backup"]').click()
 backup=Path(dl.value.path()).read_text();assert marker not in backup and 'Private grocery fixture' not in backup;assert json.loads(backup)['format']=='finkit-vault';wait_saved(pg);print('PASS encrypted backup export')
 pg.locator('#vaultLock').click();pg.locator('#vaultPassword').wait_for();assert pg.locator('#screen').inner_text()=='';assert pg.evaluate('state.transactions.length')==0;pg.locator('#vaultPassword').fill('incorrect password');pg.locator('#vaultForm button').click();pg.locator('#vaultError').filter(has_text='Incorrect password').wait_for();unlock(pg,PW);assert marker in pg.locator('#screen').inner_text();print('PASS lock scrubs rendered data and wrong password is rejected')
 pg.evaluate('vaultLastActivity=Date.now()-lockMs()-1000');pg.locator('#vaultPassword').wait_for(timeout=5000);unlock(pg,PW);print('PASS automatic inactivity lock')
 pg=reload(pg);pg.on('pageerror',lambda e:errors.append(str(e)));unlock(pg,PW);assert marker in pg.locator('#screen').inner_text();print('PASS unlock after reload (simulated persistence in inline mode)')
 nav(pg,'tools');pg.locator('#allRegions').check();assert pg.locator('[data-tool]').count()==506;pg.locator('#toolSearch').fill('SIP');pg.locator('[data-tool="sip"]').click();assert pg.locator('#calcOutput').is_visible();pg.locator('#favoriteTool').click();wait_saved(pg);pg.locator('[data-action="close"]').click();pg.locator('#toolSearch').fill('');pg.locator('[data-action="favorites"]').click();assert pg.locator('[data-tool]').count()==1;wait_saved(pg);print('PASS retained 506 calculator screens')
 stale=c.new_page();stale.on('pageerror',lambda e:errors.append(str(e)));load(stale);unlock(stale,PW);nav(pg,'settings');pg.locator('#appearance').select_option('dark');wait_saved(pg);nav(stale,'settings');stale.locator('#appearance').select_option('light');stale.wait_for_function('vaultDirty && !storageOK');saved=pg.evaluate('FinVault.read()');assert saved['revision']==pg.evaluate('vaultRevision');stale.locator('#vaultLock').click();stale.locator('#vaultPassword').wait_for();assert stale.evaluate('state.transactions.length')==0;assert stale.evaluate('!!vaultRecovery');stale.close();print('PASS stale-tab overwrite protection and encrypted unsaved recovery (adapter in inline mode)')
 pg.locator('#vaultLock').click();pg.locator('#vaultGuest').click();assert pg.evaluate('state.transactions.length')==0;assert 'Guest mode' in pg.locator('#screen').inner_text();print('PASS guest mode cannot access locked records')
 m=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,accept_downloads=True);ml,_,_=context_loader(m);mp=m.new_page();mp.on('pageerror',lambda e:errors.append(str(e)));ml(mp);unlock(mp,PW2,True);mp.locator('#mobileNav [data-page="settings"]').click();mp.locator('#importFile').set_input_files({'name':'migration.finkit','mimeType':'application/json','buffer':backup.encode()});mp.locator('#restorePassword').fill('incorrect backup password');mp.locator('#restoreForm button').click();mp.locator('#restoreError').filter(has_text='Incorrect password').wait_for();assert mp.evaluate('state.transactions.length')==0;mp.locator('#restorePassword').fill(PW);mp.locator('#restoreForm button').click();mp.locator('#modal').wait_for(state='hidden');assert mp.evaluate('state.transactions.some(t=>t.name==="Private grocery fixture")');mp.locator('#vaultLock').click();unlock(mp,PW2);assert marker in mp.locator('#screen').inner_text();assert mp.evaluate('document.documentElement.scrollWidth<=innerWidth');mp.screenshot(path=str(OUT/'finkit-v4-mobile.png'),full_page=True);print('PASS encrypted migration between separate desktop and mobile profiles; destination password retained')
 assert not errors,errors
 if not INLINE:
  mp.evaluate('navigator.serviceWorker.ready');mp.wait_for_function('navigator.serviceWorker.controller !== null');m.set_offline(True);mp.reload();unlock(mp,PW2);assert marker in mp.locator('#screen').inner_text();print('PASS native offline unlock and reload')
 else:print('SKIP native IndexedDB, storage persistence, service worker and offline reload: navigation blocked')
 b.close()
