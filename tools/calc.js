/* OT + salary calculator engine (pure functions, tested by tools/test_calc.js). Inlined into the pages by tools/calc_pages.py.
   Rates checked 2026-12-19. UPDATE HERE when the law changes. */
const R = {epfEe: .11, epfErLow: .13, epfErHigh: .12, epfLine: 5000, epfErSenior: .04, epfForeign: .02,
  socEr: .0175, socEe: .005, socEr2: .0125, sk: .0075, eis: .002, cap: 6000, minWage: 1700, actLine: 4000, otMax: 104};
const r2 = x => Math.round((x + 1e-9) * 100) / 100;
const up = x => Math.ceil(Math.round(x * 1e6) / 1e6);           // up to next ringgit, safe from float noise
// EPF Third Schedule: RM20 bands to RM5,000, RM100 bands to RM20,000, exact % above; each share rounded up
function epf(w, who) {
  if (w <= 10) return [0, 0];
  if (who === 'foreign') return [up(w * R.epfForeign), up(w * R.epfForeign)];
  const base = w > 20000 ? w : w > 5000 ? Math.ceil(w / 100) * 100 : Math.ceil(r2(w) / 20) * 20;
  if (who === 'senior') return [0, up(base * R.epfErSenior)];
  return [up(base * R.epfEe), up(base * (w <= R.epfLine ? R.epfErLow : R.epfErHigh))];
}
// PERKESO bands. First six are irregular; from RM200 they are RM100 wide, worked on the middle of the band.
// columns: upper limit, 1st category employer, employee, 2nd category employer, SKBBK, EIS each side
const LOW = [[30, .4, .1, .3, .2, .05], [50, .7, .2, .5, .3, .1], [70, 1.1, .3, .8, .5, .15], [100, 1.5, .4, 1.1, .65, .2],
  [140, 2.1, .6, 1.5, .9, .25], [200, 2.95, .85, 2.1, 1.25, .35]];
function perkesoBand(w) {
  if (w <= 0) return [0, 0, 0, 0, 0];
  const l = LOW.find(b => w <= b[0]);
  if (l) return l.slice(1);
  const m = Math.min(Math.ceil(r2(w) / 100) * 100, R.cap) - 50;
  const odd = x => r2(Math.round((x - .05) * 10) / 10 + .05);   // table amounts end in 5 sen
  const even = x => r2(Math.round(x * 10) / 10);                // table amounts end in 0 sen
  return [odd(m * R.socEr), r2(m * R.socEe), even(m * R.socEr2), odd(m * R.sk), r2(m * R.eis)];
}
// PCB, LHDN computerised method for normal remuneration (OT counts as normal remuneration since 2013).
// Estimate: January position, the same pay for 12 months, no TP1 reliefs, zakat or earlier PCB.
const TAX = {
  2026: {self: 9000, bands: [[5000, .01], [20000, .03], [35000, .06], [50000, .11], [70000, .19], [100000, .25], [400000, .26], [600000, .28], [2000000, .3]]},
  2027: {self: 12000, bands: [[5000, .01], [20000, .03], [35000, .06], [50000, .11], [70000, .18], [100000, .24], [150000, .25], [400000, .26], [600000, .28], [1000000, .3]]}
};
const cut = x => Math.floor(Math.round(x * 1e6) / 1e4) / 100;        // LHDN drops everything after 2 decimals
const sen5 = x => Math.ceil(Math.round(x * 100) / 5) * 5 / 100;      // then rounds up to 5 sen
function pcb(gross, epfEe, year, fam, kids) {                        // fam: single | spouse (not working) | working (or divorced / widowed) | nonres
  if (fam === 'nonres') return r2(sen5(cut(gross * .3)));
  const t = TAX[year], k1 = Math.min(epfEe, 4000), k2 = Math.min(cut((4000 - k1) / 11), k1);
  const p = gross - k1 + (gross - k2) * 11 - t.self - (fam === 'spouse' ? 4000 : 0) - (fam === 'single' ? 0 : 2000 * kids);
  let tax = 0;
  t.bands.forEach(([from, rate], n) => { const to = t.bands[n + 1] ? t.bands[n + 1][0] : Infinity; if (p > from) tax += (Math.min(p, to) - from) * rate; });
  if (p <= 35000) tax -= fam === 'spouse' ? 800 : 400;               // rebate
  const m = cut(Math.max(tax, 0) / 12);
  return m < 10 ? 0 : r2(sen5(m));                                   // under RM10 is not deducted
}
function calc(i) {
  const wage = r2(i.basic + i.allow), day = wage / 26, hour = i.hours > 0 ? day / i.hours : 0;
  const rate = {day: r2(day), half: r2(day / 2), hour: r2(hour), x15: r2(hour * 1.5), x2: r2(hour * 2), x3: r2(hour * 3), ph: r2(day * 2)};
  const lines = {ot: r2(rate.x15 * i.ot), restHalf: r2(rate.half * i.restHalf), restFull: r2(rate.day * i.restFull), restOt: r2(rate.x2 * i.restOt),
    ph: r2(rate.ph * i.ph), phOt: r2(rate.x3 * i.phOt)};
  const extra = r2(Object.values(lines).reduce((a, b) => a + b, 0)), gross = r2(wage + extra);
  const [epfEe, epfEr] = epf(wage, i.who);                      // OT, rest-day and holiday pay carry no EPF
  const [s1r, s1e, s2r, sk, eis] = perkesoBand(gross);          // but they do count for SOCSO / EIS
  const senior = i.who === 'senior', foreign = i.who === 'foreign';
  const ee = {epf: epfEe, socso: senior ? 0 : s1e, eis: senior || foreign ? 0 : eis, sk: i.sk || foreign ? sk : 0,
    pcb: pcb(gross, epfEe, i.year, i.fam, i.kids)};
  const er = {epf: epfEr, socso: senior ? s2r : s1r, eis: senior || foreign ? 0 : eis};
  const sum = o => r2(Object.values(o).reduce((a, b) => a + b, 0));
  return {wage, rate, lines, extra, gross, ee, er, deduct: sum(ee), net: r2(gross - sum(ee)), cost: r2(gross + sum(er)),
    warn: {min: i.basic > 0 && i.basic < R.minWage, act: wage > R.actLine, max: i.ot > R.otMax}};
}
