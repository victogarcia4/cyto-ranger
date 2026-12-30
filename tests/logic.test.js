// Run with: node tests/logic.test.js
const test=require('node:test'),assert=require('node:assert'),fs=require('fs'),vm=require('vm'),path=require('path');
const html=fs.readFileSync(path.join(__dirname,'../public/index.html'),'utf8');
const ctx=vm.createContext({});vm.runInContext(html.match(/<script>([\s\S]*)<\/script>/)[1],ctx);
const {BIO,BIO_ES,ES,NOT_TEXT,setLanguage,complement,translate,atpLedger,sayable,pickVoice}=ctx.CR;
const chain=g=>translate(complement(BIO.genes[g])).join('-');
test('genes',()=>{assert.equal(chain('G1'),'Met-Asn-Val-Ser');assert.equal(chain('G2'),'Met-Phe-Ala-Gly-Ile');assert.equal(chain('G3'),'Met-Ile-Ala-Gly-Ile');assert.equal(chain('G4'),chain('G2'));assert.equal(complement(BIO.genes.G2),'AUGUUUGCAGGCAUUUAA')});
test('codon table matches the standard genetic code',()=>{const B='UCAG',A='FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG',L={F:'Phe',L:'Leu',S:'Ser',Y:'Tyr','*':'STOP',C:'Cys',W:'Trp',P:'Pro',H:'His',Q:'Gln',R:'Arg',I:'Ile',M:'Met',T:'Thr',N:'Asn',K:'Lys',V:'Val',A:'Ala',D:'Asp',E:'Glu',G:'Gly'};for(const [c,a] of Object.entries(BIO.codons))assert.equal(a,L[A[B.indexOf(c[0])*16+B.indexOf(c[1])*4+B.indexOf(c[2])]],c)});
test('G3 is missense and G4 is silent, each by one base',()=>{const d=(a,b)=>[...a].filter((x,i)=>x!==b[i]).length;assert.equal(d(BIO.genes.G2,BIO.genes.G3),1);assert.equal(d(BIO.genes.G2,BIO.genes.G4),1);assert.notEqual(chain('G3'),chain('G2'));assert.equal(chain('G4'),chain('G2'))});
test('ATP ledger is 36 net, 38 max',()=>{const l=atpLedger();assert.deepEqual([l.net,l.max,l.nadh,l.fadh2,l.co2],[36,38,10,2,6])});
test('ledger agrees with phase entry values',()=>{const e=BIO.entry[3];assert.deepEqual([e.atp,e.nadh,e.fadh2,e.co2],[4,10,2,6])});
test('spoken text has no symbols a voice would misread',()=>{const lines=[...Object.values(BIO.wrong),...[BIO.stage1,BIO.stage2,BIO.stage3,BIO.stage4].flatMap(b=>[b.clear,b.welcome,...b.phases.flatMap(p=>[p.goal,p.fact,...p.steps.map(s=>s.say)])])];for(const l of lines)assert.doesNotMatch(sayable(l),/[₂⁺×−]|NADH|ATP\b|[mt]RNA|RNase|CDK|cdc2|MPF|p53/,l)});
const v=(name,lang='en-US',localService=true)=>({name,lang,localService,voiceURI:name});
test('voice choice: US female first',()=>{
  assert.equal(pickVoice([v('Microsoft David'),v('Microsoft Zira'),v('Microsoft Hazel','en-GB')]).voice.name,'Microsoft Zira');
  assert.equal(pickVoice([v('Alex'),v('Samantha')]).voice.name,'Samantha');
  assert.equal(pickVoice([v('Microsoft David')]).exact,false);
  assert.equal(pickVoice([]).voice,null);
  assert.equal(pickVoice([v('Microsoft Zira'),v('X')],'X').voice.name,'X')});
test('single file: no external requests',()=>assert.doesNotMatch(html,/https?:\/\//));
test('Spanish: every BIO text has a translation',()=>{const gaps=[];(function walk(v,k){if(NOT_TEXT.has(k))return;if(typeof v==='string'){if(/[A-Za-z]{3}/.test(v)&&ES[v]===undefined&&!/^(ATP|NADH|FADH₂)$/.test(v))gaps.push(v)}else if(v&&typeof v==='object')for(const [q,x] of Object.entries(v))walk(x,q)})(BIO);assert.equal(gaps.join('|'),'')});
test('Spanish: same numbers and structure as English',()=>{const nums=s=>(s.match(/\d+(\.\d+)?/g)||[]).sort().join();const a=[...BIO.stage1.phases,...BIO.stage2.phases,...BIO.stage3.phases,...BIO.stage4.phases],b=[...BIO_ES.stage1.phases,...BIO_ES.stage2.phases,...BIO_ES.stage3.phases,...BIO_ES.stage4.phases];a.forEach((p,i)=>{assert.equal(nums(p.goal),nums(b[i].goal));assert.equal(nums(p.fact),nums(b[i].fact));assert.equal(p.steps.length,b[i].steps.length)});assert.equal(JSON.stringify(BIO.ledger.map(r=>r.atp)),JSON.stringify(BIO_ES.ledger.map(r=>r.atp)));assert.equal(JSON.stringify(BIO.genes),JSON.stringify(BIO_ES.genes));for(const [e,s] of Object.entries(ES))assert.equal((e.match(/\{\d\}/g)||[]).sort().join(),(s.match(/\{\d\}/g)||[]).sort().join(),e)});
test('Spanish: spoken text has no misread symbols',()=>{setLanguage('es');for(const l of [...[...BIO_ES.stage1.phases,...BIO_ES.stage2.phases,...BIO_ES.stage3.phases,...BIO_ES.stage4.phases].flatMap(p=>[p.goal,p.fact,...p.steps.map(s=>s.say)]),...Object.values(BIO_ES.wrong),BIO_ES.stage1.clear,BIO_ES.stage2.clear,BIO_ES.stage3.clear,BIO_ES.stage4.clear])assert.doesNotMatch(sayable(l),/[₂⁺×−]|NADH|ATP\b|ARN[mta]|CDK|cdc2|MPF|p53/,l);setLanguage('en')});
test('Spanish voice: female, US or Mexico first, never English',()=>{
  const l=[v('Microsoft Zira'),v('Microsoft Raul','es-MX'),v('Microsoft Sabina','es-MX'),v('Microsoft Helena','es-ES')];
  assert.equal(pickVoice(l,'','es').voice.name,'Microsoft Sabina');assert.equal(pickVoice(l,'').voice.name,'Microsoft Zira');
  assert.equal(pickVoice([v('Microsoft Zira')],'','es').voice,null)});
