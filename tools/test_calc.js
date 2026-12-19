// node tools/test_calc.js
const fs = require('fs'), assert = require('assert');
const {calc, epf, perkesoBand, pcb} = new Function(fs.readFileSync(__dirname + '/calc.js', 'utf8') + ';return {calc, epf, perkesoBand, pcb}')();
// PERKESO official schedule incl. SKBBK (perkeso.gov.my): upper, 1st cat employer, employee, SKBBK, 2nd cat employer
const S = `30 .40 .10 .20 .30|50 .70 .20 .30 .50|70 1.10 .30 .50 .80|100 1.50 .40 .65 1.10|140 2.10 .60 .90 1.50|200 2.95 .85 1.25 2.10|300 4.35 1.25 1.85 3.10|400 6.15 1.75 2.65 4.40|500 7.85 2.25 3.35 5.60|600 9.65 2.75 4.15 6.90|700 11.35 3.25 4.85 8.10|800 13.15 3.75 5.65 9.40|900 14.85 4.25 6.35 10.60|1000 16.65 4.75 7.15 11.90|1100 18.35 5.25 7.85 13.10|1200 20.15 5.75 8.65 14.40|1300 21.85 6.25 9.35 15.60|1400 23.65 6.75 10.15 16.90|1500 25.35 7.25 10.85 18.10|1600 27.15 7.75 11.65 19.40|1700 28.85 8.25 12.35 20.60|1800 30.65 8.75 13.15 21.90|1900 32.35 9.25 13.85 23.10|2000 34.15 9.75 14.65 24.40|2100 35.85 10.25 15.35 25.60|2200 37.65 10.75 16.15 26.90|2300 39.35 11.25 16.85 28.10|2400 41.15 11.75 17.65 29.40|2500 42.85 12.25 18.35 30.60|2600 44.65 12.75 19.15 31.90|2700 46.35 13.25 19.85 33.10|2800 48.15 13.75 20.65 34.40|2900 49.85 14.25 21.35 35.60|3000 51.65 14.75 22.15 36.90|3100 53.35 15.25 22.85 38.10|3200 55.15 15.75 23.65 39.40|3300 56.85 16.25 24.35 40.60|3400 58.65 16.75 25.15 41.90|3500 60.35 17.25 25.85 43.10|3600 62.15 17.75 26.65 44.40|3700 63.85 18.25 27.35 45.60|3800 65.65 18.75 28.15 46.90|3900 67.35 19.25 28.85 48.10|4000 69.15 19.75 29.65 49.40|4100 70.85 20.25 30.35 50.60|4200 72.65 20.75 31.15 51.90|4300 74.35 21.25 31.85 53.10|4400 76.15 21.75 32.65 54.40|4500 77.85 22.25 33.35 55.60|4600 79.65 22.75 34.15 56.90|4700 81.35 23.25 34.85 58.10|4800 83.15 23.75 35.65 59.40|4900 84.85 24.25 36.35 60.60|5000 86.65 24.75 37.15 61.90|5100 88.35 25.25 37.85 63.10|5200 90.15 25.75 38.65 64.40|5300 91.85 26.25 39.35 65.60|5400 93.65 26.75 40.15 66.90|5500 95.35 27.25 40.85 68.10|5600 97.15 27.75 41.65 69.40|5700 98.85 28.25 42.35 70.60|5800 100.65 28.75 43.15 71.90|5900 102.35 29.25 43.85 73.10|6000 104.15 29.75 44.65 74.40`
  .split('|').map(r => r.split(' ').map(Number));
assert.equal(S.length, 64);
let lo = 0;
for (const [u, er, ee, sk, er2] of S) for (const w of [lo + .01, u]) { const b = perkesoBand(w); assert.deepEqual([b[0], b[1], b[3], b[2]], [er, ee, sk, er2], 'wage ' + w); if (w === u) lo = u; }
assert.deepEqual(perkesoBand(9999), [104.15, 29.75, 74.4, 44.65, 11.9]);
assert.deepEqual([perkesoBand(250)[4], perkesoBand(1000)[4], perkesoBand(3000)[4]], [.5, 1.9, 5.9]);
// EPF: published rows
for (const [w, who, e] of [[3000, 'local', [330, 390]], [2980.01, 'local', [330, 390]], [5000, 'local', [550, 650]], [5000.01, 'local', [561, 612]],
  [20, 'local', [3, 3]], [10, 'local', [0, 0]], [20001, 'local', [2201, 2401]], [3000, 'senior', [0, 120]], [1700, 'foreign', [34, 34]], [1701, 'foreign', [35, 35]]])
  assert.deepEqual(epf(w, who), e, w + who);
// worked example: RM2,600 -> 100/day, 12.50/hour
const z = {basic: 2600, allow: 0, hours: 8, ot: 10, restHalf: 1, restFull: 1, restOt: 2, ph: 1, phOt: 2, who: 'local', sk: true, year: 2026, fam: 'single', kids: 0};
let c = calc(z);
assert.deepEqual(c.rate, {day: 100, half: 50, hour: 12.5, x15: 18.75, x2: 25, x3: 37.5, ph: 200});
assert.deepEqual(c.lines, {ot: 187.5, restHalf: 50, restFull: 100, restOt: 50, ph: 200, phOt: 75});
assert.equal(c.extra, 662.5); assert.equal(c.gross, 3262.5);
assert.deepEqual(c.ee, {epf: 286, socso: 16.25, eis: 6.5, sk: 24.35, pcb: 0});   // EPF on 2,600 only; SOCSO/EIS on 3,262.50
assert.equal(c.net, 2929.4); assert.equal(c.cost, 3663.85);   // 3,262.50 + 338 + 56.85 + 6.50
c = calc({...z, who: 'foreign', sk: false}); assert.equal(c.ee.eis, 0); assert.equal(c.ee.sk, 24.35); assert.equal(c.ee.epf, 52);
c = calc({...z, who: 'senior', sk: false}); assert.deepEqual(c.ee, {epf: 0, socso: 0, eis: 0, sk: 0, pcb: pcb(3262.5, 0, 2026, 'single', 0)}); assert.equal(c.er.socso, 40.6);
c = calc({...z, basic: 0, ot: 0, restHalf: 0, restFull: 0, restOt: 0, ph: 0, phOt: 0}); assert.equal(c.net, 0);
assert.equal(calc({...z, hours: 0}).lines.ot, 0);
assert.equal(calc({...z, basic: 3000}).rate.x15, 21.63);
assert(calc({...z, basic: 4000.01}).warn.act && !calc({...z, basic: 4000}).warn.act && calc({...z, basic: 1699}).warn.min);
// PCB. LHDN 2027 specification, January example: RM5,500, EPF RM605, category 3, 3 children -> RM95.00
assert.equal(pcb(5500, 605, 2027, 'working', 3), 95);
assert.equal(pcb(3000, 330, 2027, 'nonres', 0), 900);             // LHDN non-resident example
// independent version using the LHDN M / R / B table, swept over salaries
const MRB = {2026: [[5000, .01, -400, -800], [20000, .03, -250, -650], [35000, .06, 600, 600], [50000, .11, 1500, 1500], [70000, .19, 3700, 3700], [100000, .25, 9400, 9400], [400000, .26, 84400, 84400], [600000, .28, 136400, 136400], [2000000, .3, 528400, 528400]],
  2027: [[5000, .01, -400, -800], [20000, .03, -250, -650], [35000, .06, 600, 600], [50000, .11, 1500, 1500], [70000, .18, 3700, 3700], [100000, .24, 9100, 9100], [150000, .25, 21100, 21100], [400000, .26, 83600, 83600], [600000, .28, 135600, 135600], [1000000, .3, 247600, 247600]]};
for (const y of [2026, 2027]) for (const fam of ['single', 'spouse', 'working']) for (const kids of [0, 2]) for (let g = 1700; g < 200000; g += 333) {
  const e = epf(g, 'local')[0], k1 = Math.min(e, 4000), k2 = Math.min(Math.floor((4000 - k1) / 11 * 100 + 1e-6) / 100, k1);
  const P = (g - k1) + (g - k2) * 11 - (y === 2026 ? 9000 : 12000) - (fam === 'spouse' ? 4000 : 0) - (fam === 'single' ? 0 : kids * 2000);
  const row = MRB[y].filter(b => P > b[0]).pop(); let want = 0;
  if (row) { const c = Math.floor(((P - row[0]) * row[1] + row[fam === 'spouse' ? 3 : 2]) / 12 * 100 + 1e-4); want = c < 1000 ? 0 : Math.ceil(c / 5) * 5 / 100; }
  assert(Math.abs(pcb(g, e, y, fam, kids) - want) < .001, [y, fam, kids, g, want, pcb(g, e, y, fam, kids)].join());
}
// published 2026 amounts (onecalcs.com, checked 2026-12-19): gross, single, spouse works + 2 kids, spouse not working + 2 kids
for (const [g, a, b, c2] of [[3000, 0, 0, 0], [4000, 50, 0, 0], [5000, 110, 90, 70], [6000, 207.5, 170.85, 134.2], [8000, 514.2, 450.85, 387.5], [10000, 929.2, 845.85, 767.5], [15000, 2179.2, 2095.85, 2012.5], [20000, 3429.2, 3345.85, 3262.5]]) {
  const e = epf(g, 'local')[0]; assert.deepEqual([pcb(g, e, 2026, 'single', 0), pcb(g, e, 2026, 'working', 2), pcb(g, e, 2026, 'spouse', 2)], [a, b, c2], 'PCB ' + g);
}
console.log('PCB single 2026/2027:', [3000, 4000, 5000, 6000, 8000, 10000].map(g => g + ': ' + pcb(g, epf(g, 'local')[0], 2026, 'single', 0) + '/' + pcb(g, epf(g, 'local')[0], 2027, 'single', 0)).join('  '));
console.log('all calculator tests passed');
