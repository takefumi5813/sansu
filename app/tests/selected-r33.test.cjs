'use strict';
const test=require('node:test');const assert=require('node:assert/strict');
const fs=require('node:fs');const path=require('node:path');
const C=require('../src/core.js');
const one=require('../content/selected-r33-oneline.json'),plan=require('../content/scope-plan.json'),cls=require('../content/notion-classification.json');
const rawOne=a=>a.terms?a.terms.join(':'):a.items?a.items.join('、'):a.n+'/'+a.d;
const raw=a=>a.parts?a.parts.map(rawOne):rawOne(a);
test('R33（投影図・回転体）：代表5問・1単位1問・図・正答とcheckpoint・Notion出典・Notion細分類の難易度',()=>{
 assert.equal(one.problems.length,5);assert.equal(new Set(one.units.map(u=>u.id)).size,5);
 for(const p of one.problems){
  assert.match(p.id,/^R33H/);assert.deepEqual(p.scopeUnits,['R33']);assert.equal(p.homeStudy,true);
  assert.ok(p.figureRequired&&fs.existsSync(path.join(__dirname,'..','dist',p.figure)),p.id);
  assert.match(p.source.url,/^https:\/\/app\.notion\.com\/[0-9a-f]{32}$/);
  assert.ok(C.grade(raw(p.answer),p.answer).correct,p.id);
  const cps=p.explanation.steps.filter(s=>s.checkpoint);assert.ok(cps.length>=1,p.id);
  for(const c of cps)assert.ok(C.grade(raw(c.checkpoint.answer),c.checkpoint.answer).correct,p.id);
  assert.ok(p.explanation.steps.length>=4&&p.explanation.steps.length<=8);
  assert.ok(one.units.some(u=>u.id===p.unitId&&u.representativeId===p.id));
  const row=cls.problems[p.source.url.slice(-32)];assert.ok(row,p.id);assert.equal(row.difficulty,p.difficulty,p.id);assert.equal(row.rep,true,p.id);
 }
});
test('R33：子どもが書きそうな答えの形',()=>{
 const g=(id,ans)=>C.grade(ans,one.problems.find(x=>x.id===id).answer).correct;
 assert.equal(g('R33H④-3',['263.76','282.6']),true);assert.equal(g('R33H④-3',['263.76cm³','282.6cm²']),true);assert.equal(g('R33H④-3',['791.28','282.6']),false);
 assert.equal(g('R33H⑥-2','703.36'),true);assert.equal(g('R33H⑥-2','703.36cm³'),true);assert.equal(g('R33H⑥-2','1406.72'),false);
 assert.equal(g('R33H⑥-4','5'),true);assert.equal(g('R33H⑥-4','5cm'),true);assert.equal(g('R33H⑥-4','10'),false);
 assert.equal(g('R33H⑦-3','520'),true);assert.equal(g('R33H⑦-3','600'),false);
 assert.equal(g('R33H⑦-4',['12','8','461.76','377.12']),true);assert.equal(g('R33H⑦-4',['12個','8個','461.76','377.12']),true);assert.equal(g('R33H⑦-4',['12','8','461.76','409.12']),false);
});
test('出題範囲：直近R33、次回グノレブ（12/11の次）はR32・R33',()=>{
 assert.equal(plan.recentLesson.unit,'R33');assert.deepEqual(plan.nextAssessment.activeLearnedUnits,['R32','R33']);
});
