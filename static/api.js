/* المكان الوحيد اللي بيكلم الـ Backend */
window.VSApi = {
  async request(path, options = {}) {
    const init = { method: options.method || 'GET', credentials: 'same-origin', headers: {} };
    if (init.method !== 'GET') {
      const t = await fetch('/api/csrf', { credentials: 'same-origin' });
      init.headers['X-CSRFToken'] = (await t.json()).token;
      init.headers['Content-Type'] = 'application/json';
      init.body = JSON.stringify(options.body || {});
    }
    const res = await fetch(path, init);
    const data = await res.json().catch(() => ({}));
    if (!res.ok) { const err = new Error(data.error || 'Request failed'); err.status = res.status; throw err; }
    return data;
  },
  async uploadEvidence(file) { return { name: file.name, size: file.size, type: file.type, localOnly: true }; },
  async analyzeAssessment(answers) { return { score: window.VSStore.scoreAnswers(answers), source: 'rule-based demo' }; }
};
