/* Tax relief checker engine, YA2026 (tested by tools/test_tax.js). Runs after calc.js: reuses TAX and r2.
   Limits checked 2026-12-21 against HASiL e-Buletin 3/2026 and the LHDN YA2026 relief infographic. UPDATE HERE each year.
   Deliberately basic: room left per relief + rough tax. Receipts, PCB paid and refund estimate live in the paid template (#14). */
const LIM = {life: 2500, sport: 1000, tour: 1000, med: 10000, parent: 8000, ins: 3000, edumed: 4000, prs: 3000, sspn: 8000, study: 7000, child: 3000, ev: 2500};
function taxOn(ci) {
  let t = 0;
  TAX[2026].bands.forEach(([from, rate], n) => { const to = TAX[2026].bands[n + 1] ? TAX[2026].bands[n + 1][0] : Infinity; if (ci > from) t += (Math.min(ci, to) - from) * rate; });
  return t;
}
function relief(i) {                                   // i: month, bonus, spouse (bool, not working), kids, and one amount per LIM key
  const income = i.month * 12 + i.bonus;
  const auto = {self: TAX[2026].self, epf: Math.min(r2(income * .11), 4000),   // shortcut: 11% employee EPF, under-60 Malaysians
    socso: Math.min(r2(Math.min(i.month, 6000) * .007 * 12), 350), spouse: i.spouse ? 4000 : 0, kids: 2000 * i.kids};
  const left = {}, used = {};
  for (const k in LIM) { used[k] = Math.min(i[k], LIM[k]); left[k] = LIM[k] - used[k]; }
  const add = o => Object.values(o).reduce((a, b) => a + b, 0);
  const total = r2(add(auto) + add(used)), ci = Math.max(0, r2(income - total));
  const tax = Math.max(0, r2(taxOn(ci) - (ci <= 35000 ? (i.spouse ? 800 : 400) : 0)));
  let rate = 0;
  if (tax > 0) for (const [from, r] of TAX[2026].bands) if (ci > from) rate = r;
  return {income, auto, used, left, total, ci, tax, rate, leftAll: add(left)};
}
