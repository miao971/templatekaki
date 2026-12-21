const $ = id => document.getElementById(id), F = $('calc');
const rm = x => 'RM' + x.toLocaleString('en-MY', {minimumFractionDigits: 2, maximumFractionDigits: 2});
const NUM = ['month', 'bonus', 'kids', ...Object.keys(LIM)], KEY = 'tk-tax';
function draw() {
  $('f-kids').hidden = F.fam.value === 'single';
  const i = {spouse: F.fam.value === 'spouse'};
  for (const k of NUM) {
    const f = F.elements[k], v = parseFloat(f.value), ok = f.value === '' ? !f.validity.badInput : f.validity.valid;
    f.setAttribute('aria-invalid', String(!ok));
    i[k] = ok && v > 0 ? v : 0;
  }
  if (F.fam.value === 'single') i.kids = 0;
  const o = relief(i), put = (k, v) => document.querySelectorAll(`[data-o="${k}"]`).forEach(e => { e.textContent = v; });
  for (const k in LIM) put('left.' + k, rm(o.left[k]));
  for (const k of ['leftAll', 'total', 'ci', 'tax']) put(k, rm(o[k]));
  put('rate', Math.round(o.rate * 100) + '%'); put('per100', rm(o.rate * 100));
  $('l-save').hidden = !o.rate; $('w-zero').hidden = !!o.rate || !o.income;
  $('w-bad').hidden = !F.querySelector('[aria-invalid=true]');
}
try { const s = JSON.parse(sessionStorage.getItem(KEY)); if (s) for (const k of [...NUM, 'fam']) if (k in s) F.elements[k].value = s[k]; } catch (e) {}
F.addEventListener('input', () => { draw(); try { const s = {}; for (const k of [...NUM, 'fam']) s[k] = F.elements[k].value; sessionStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {} });
F.addEventListener('submit', e => e.preventDefault());
$('clear').addEventListener('click', () => { for (const k of NUM) F.elements[k].value = ''; F.dispatchEvent(new Event('input')); F.month.focus(); });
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
