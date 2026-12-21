// node tools/test_tax.js
const fs = require('fs'), assert = require('assert');
const src = ['calc.js', 'tax.js'].map(f => fs.readFileSync(__dirname + '/' + f, 'utf8')).join('\n');
const {relief, taxOn, LIM} = new Function(src + ';return {relief, taxOn, LIM}')();
const zero = Object.fromEntries(Object.keys(LIM).map(k => [k, 0]));
const base = {month: 0, bonus: 0, spouse: false, kids: 0, ...zero};
// YA2026 schedule spot checks (0-5k 0%, 5-20k 1%, 20-35k 3%, 35-50k 6%, 50-70k 11%, 70-100k 19%)
assert.equal(taxOn(5000), 0); assert.equal(taxOn(20000), 150); assert.equal(taxOn(35000), 600);
assert.equal(taxOn(50000), 1500); assert.equal(taxOn(70000), 3700); assert.equal(taxOn(100000), 9400);
// RM5,000 a month, single: 60,000 - 9,000 - 4,000 EPF - 350 SOCSO = 46,650 -> 600 + 11,650 x 6% = 1,299
let r = relief({...base, month: 5000});
assert.deepEqual([r.auto.epf, r.auto.socso, r.ci, r.tax, r.rate], [4000, 350, 46650, 1299, .06]);
assert.equal(r.leftAll, Object.values(LIM).reduce((a, b) => a + b));
// spending is capped at each limit; extra spend gives no extra relief
r = relief({...base, month: 5000, life: 3000, sport: 400});
assert.deepEqual([r.used.life, r.left.life, r.left.sport, r.ci], [2500, 0, 600, 43750]);
// low income: rebate brings tax to 0, and rate is 0 so no "save per RM100" claim
r = relief({...base, month: 2500});
assert.deepEqual([r.ci, r.tax, r.rate], [Math.round((30000 - 9000 - 3300 - 210) * 100) / 100, 0, 0]);
// spouse not working + 2 kids: extra 4,000 + 4,000 relief and RM800 rebate under 35k
r = relief({...base, month: 4000, spouse: true, kids: 2});
assert.deepEqual([r.ci, r.tax], [48000 - 9000 - 4000 - 336 - 4000 - 4000, 0]);
console.log('all tax relief tests passed');
