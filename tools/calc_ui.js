const $ = id => document.getElementById(id), F = $('calc');
const rm = x => 'RM' + x.toLocaleString('en-MY', {minimumFractionDigits: 2, maximumFractionDigits: 2});
const NUM = ['basic', 'allow', 'hours', 'ot', 'restHalf', 'restFull', 'restOt', 'ph', 'phOt', 'kids'], SEL = ['who', 'year', 'fam'];
let out;
function read() {
  const i = {who: F.who.value, year: F.year.value, fam: F.fam.value, sk: F.sk.checked};
  for (const k of NUM) {
    const f = F.elements[k], v = parseFloat(f.value), ok = f.value === '' ? !f.validity.badInput : f.validity.valid;
    f.setAttribute('aria-invalid', String(!ok));
    i[k] = ok && v > 0 ? v : 0;
  }
  return i;
}
function draw() {
  const foreign = F.who.value === 'foreign';
  F.sk.disabled = foreign; if (foreign) F.sk.checked = true;
  $('f-kids').hidden = F.fam.value === 'single' || F.fam.value === 'nonres';
  const i = read(); out = calc(i);
  const put = (k, v) => document.querySelectorAll(`[data-o="${k}"]`).forEach(e => { e.textContent = rm(v); });
  for (const g of ['rate', 'lines', 'ee', 'er']) for (const k in out[g]) put(g + '.' + k, out[g][k]);
  for (const k of ['wage', 'extra', 'gross', 'deduct', 'net', 'cost']) put(k, out[k]);
  for (const k in out.lines) $('l-' + k).hidden = !out.lines[k];
  for (const k in out.warn) $('w-' + k).hidden = !out.warn[k];
  $('w-bad').hidden = !F.querySelector('[aria-invalid=true]');
  $('w-hours').hidden = i.hours > 0;
}
const KEY = 'tk-ot';
if (new Date() >= new Date('2027-01-01T00:00:00+08:00')) F.year.value = '2027';
try { const s = JSON.parse(sessionStorage.getItem(KEY)); if (s) { for (const k of [...NUM, ...SEL]) if (k in s) F.elements[k].value = s[k]; F.sk.checked = s.sk; } } catch (e) {}
F.addEventListener('input', () => { draw(); try { const s = {sk: F.sk.checked}; for (const k of [...NUM, ...SEL]) s[k] = F.elements[k].value; sessionStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {} });
F.addEventListener('submit', e => e.preventDefault());
$('clear').addEventListener('click', () => { for (const k of NUM) F.elements[k].value = k === 'hours' ? 8 : ''; F.dispatchEvent(new Event('input')); F.basic.focus(); });
$('copy').addEventListener('click', async () => {
  const rows = [...document.querySelectorAll('#result tr')].filter(r => !r.hidden).map(r => [...r.cells].map(c => c.textContent.trim()).join(': '));
  const text = document.querySelector('h1').textContent + '\n' + rows.join('\n') + '\n' + $('pcb').textContent + '\n' + document.querySelector('link[rel=canonical]').href;
  let ok = true;
  try { await navigator.clipboard.writeText(text); } catch (e) {
    const t = document.createElement('textarea'); t.value = text; document.body.append(t); t.select(); ok = document.execCommand('copy'); t.remove();
  }
  $('copied').textContent = ok ? $('copy').dataset.ok : $('copy').dataset.no;
});
draw();
