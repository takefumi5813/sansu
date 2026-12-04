'use strict';
const test=require('node:test');const assert=require('node:assert/strict');
const fs=require('node:fs');const path=require('node:path');
const C=require('../src/core.js');
const one=require('../content/selected-r32-oneline.json'),plan=require('../content/scope-plan.json'),cls=require('../content/notion-classification.json');
const rawOne=a=>a.terms?a.terms.join(':'):a.items?a.items.join('、'):a.n+'/'+a.d;
const raw=a=>a.parts?a.parts.map(rawOne):rawOne(a);
test('R32（円すい・角すい）：代表14問・1単位1問・図・正答とcheckpoint・Notion出典・Notion細分類の難易度',()=>{
 assert.equal(one.problems.length,14);assert.equal(new Set(one.units.map(u=>u.id)).size,14);
 for(const p of one.problems){
  assert.match(p.id,/^R32(H|N|T)/);assert.deepEqual(p.scopeUnits,['R32']);
  if(p.figureRequired)assert.ok(fs.existsSync(path.join(__dirname,'..','dist',p.figure)),p.id);
  else assert.ok(['R32T⑥-1(3)','R32T⑥-1(4)','R32T⑥-2'].includes(p.id),p.id);
  assert.match(p.source.url,/^https:\/\/app\.notion\.com\/[0-9a-f]{32}$/);
  assert.ok(C.grade(raw(p.answer),p.answer).correct,p.id);
  const cps=p.explanation.steps.filter(s=>s.checkpoint);assert.ok(cps.length>=1,p.id);
  for(const c of cps)assert.ok(C.grade(raw(c.checkpoint.answer),c.checkpoint.answer).correct,p.id);
  assert.ok(p.explanation.steps.length>=4&&p.explanation.steps.length<=8);
  assert.ok(one.units.some(u=>u.id===p.unitId&&u.representativeId===p.id));
  const row=cls.problems[p.source.url.slice(-32)];assert.ok(row,p.id);assert.equal(row.difficulty,p.difficulty,p.id);assert.equal(row.rep,true,p.id);
 }
 assert.deepEqual(one.problems.filter(p=>p.category==='oneline').map(p=>p.id).sort(),['R32T⑥-1(3)','R32T⑥-1(4)','R32T⑥-2']);
});
test('R32：子どもが書きそうな答えの形',()=>{
 const g=(id,ans)=>C.grade(ans,one.problems.find(x=>x.id===id).answer).correct;
 assert.equal(g('R32N①-1',['9','1/3']),true);assert.equal(g('R32N①-1',['9cm³','1/3倍']),true);assert.equal(g('R32N①-1',['27','1/3']),false);
 assert.equal(g('R32H①-3',['1280','800']),true);assert.equal(g('R32H①-3',['1280','736']),false);
 assert.equal(g('R32H③-1',['301.44','301.44']),true);assert.equal(g('R32H③-1',['301.44cm³','301.44cm²']),true);assert.equal(g('R32H③-1',['301.44','188.4']),false);
 assert.equal(g('R32H④-1',['18840','3768']),true);assert.equal(g('R32H④-2',['502.4','434']),true);assert.equal(g('R32H④-2',['502.4','314']),false);
 assert.equal(g('R32H④-4',['504','480']),true);assert.equal(g('R32H④-4',['504','496']),false);
 assert.equal(g('R32H⑤-3',['6','15','20','1808.64','4408.56']),true);assert.equal(g('R32H⑤-3',['6','15','12','1808.64','4408.56']),false);
 assert.equal(g('R32H⑥-3',['9','40']),true);assert.equal(g('R32H⑥-3',['9cm','40cm']),true);
 assert.equal(g('R32T⑤-2','50.24'),true);assert.equal(g('R32T⑤-2','28.26'),false);
 assert.equal(g('R32T⑤-3',['37.68','50.24','25.12']),true);assert.equal(g('R32T⑤-3',['33.12','75.36','25.12']),false);
 assert.equal(g('R32T⑥-1(3)','247'),true);assert.equal(g('R32T⑥-1(3)','247秒'),true);
 assert.equal(g('R32T⑥-1(4)','2700'),true);assert.equal(g('R32T⑥-1(4)','2700円'),true);assert.equal(g('R32T⑥-1(4)','500'),false);
 assert.equal(g('R32T⑥-1(5)','7'),true);
 assert.equal(g('R32T⑥-2',['10','153','70']),true);assert.equal(g('R32T⑥-2',['9','153','105']),false);
});
test('出題範囲：直近R32、次回グノレブ（12/11、No.28〜31）はR28〜R31のまま（R32は入れない）',()=>{
 assert.equal(plan.recentLesson.unit,'R32');assert.deepEqual(plan.nextAssessment.activeLearnedUnits,['R28','R29','R30','R31']);
});
