// Node's native Web Crypto; no financial records or external services.
const assert=require('node:assert/strict');require('../vault.js');
(async()=>{
 const password='a unique long passphrase 2026',data={transactions:[{name:'private example',amount:43210}],assets:[],goals:[]};
 const session=await FinVault.newKey(password),a=await FinVault.seal(session,data),b=await FinVault.seal(session,data);
 assert.equal(session.key.extractable,false);assert.equal(session.key.algorithm.length,256);assert.equal(a.iterations,600000);assert.notEqual(a.iv,b.iv);assert.notEqual(a.data,b.data);assert(!JSON.stringify(a).includes('private example'));assert(!JSON.stringify(a).includes('43210'));console.log('PASS AES-256-GCM, 600k PBKDF2, nonextractable key, fresh IV, no plaintext in envelope');
 assert.deepEqual((await FinVault.open(JSON.parse(JSON.stringify(a)),password)).state,data);console.log('PASS encrypted backup round trip');
 await assert.rejects(FinVault.open(a,'wrong password'),/Incorrect password/);let x=Buffer.from(a.data,'base64');x[0]^=1;await assert.rejects(FinVault.open({...a,data:x.toString('base64')},password),/damaged/);console.log('PASS wrong password and tampering rejected');
 await assert.rejects(FinVault.newKey('short'),/at least/);await assert.rejects(FinVault.open({...a,iterations:1},password),/Unsupported/);await assert.rejects(FinVault.open({...a,iv:'a'},password),/Invalid/);console.log('PASS weak passwords and malformed envelope rejected');
 const other=await FinVault.newKey('another strong passphrase');const migrated=await FinVault.seal(other,(await FinVault.open(a,password)).state);assert.deepEqual((await FinVault.open(migrated,'another strong passphrase')).state,data);await assert.rejects(FinVault.open(migrated,password));console.log('PASS migration and re-encryption under destination password');
})().catch(e=>{console.error(e);process.exitCode=1});
