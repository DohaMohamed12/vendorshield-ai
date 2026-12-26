/* لمعة الزجاج بتتبع الماوس */
document.addEventListener('pointermove', e => {
  const el = e.target.closest('.panel,.metric-card,.report-card,.login-form-wrap');
  if (!el) return;
  const r = el.getBoundingClientRect();
  el.style.setProperty('--mx', (e.clientX - r.left) + 'px');
  el.style.setProperty('--my', (e.clientY - r.top) + 'px');
});
