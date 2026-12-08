from pathlib import Path
from playwright.sync_api import sync_playwright
import re, xml.etree.ElementTree as ET, os
root=Path(__file__).resolve().parent.parent
pages=list((root/'calculators').glob('*.html'));assert len(pages)==255
assert len(ET.parse(root/'sitemap.xml').getroot())==256
for page in pages:
 text=page.read_text();assert '<title>' in text and 'rel="canonical"' in text
 for link in re.findall(r'href="([^"#]+)"',text):
  if link.startswith(('http:','https:')):continue
  target=(page.parent/link.split('?')[0]);assert target.exists(),(page,link)
print('PASS 254 calculator pages, directory, 256 sitemap URLs and local links')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox']);pg=b.new_page(viewport={'width':390,'height':844});errors=[];pg.on('pageerror',lambda e:errors.append(str(e)))
 for id,field,value,result in [('us-single','income','50400','5,800'),('sip','rate','0','240,000')]:
  html=(root/'calculators'/f'{id}.html').read_text();html=re.sub(r'<script[^>]*></script>|<link[^>]+>','',html);pg.set_content(html);pg.add_style_tag(content=(root/'style.css').read_text());pg.add_style_tag(content=(root/'calculators/page.css').read_text());pg.add_script_tag(content=(root/'engine.js').read_text());pg.add_script_tag(content=(root/'calculators/page.js').read_text());pg.locator(f'[name="{field}"]').fill(value)
  if id=='sip':pg.locator('[name="monthly"]').fill('1000')
  assert result in pg.locator('#seoResults').inner_text(),pg.locator('#seoResults').inner_text()
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
 assert not errors,errors
 print('PASS functional standalone tax and SIP pages on mobile');b.close()
