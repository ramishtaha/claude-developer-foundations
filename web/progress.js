/* Local progress is optional. Never replace invalid stored bytes implicitly. */
(function (root) {
  'use strict';
  const map = value => value !== null && typeof value === 'object' && !Array.isArray(value);
  const id = value => typeof value === 'string' && /^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(value);
  const only = (value, names) => Object.keys(value).every(key => names.includes(key));
  const fresh = () => ({version: 1, lessons: {}});
  function valid(value) {
    if (!map(value) || value.version !== 1 || !map(value.lessons) || !only(value, ['version', 'lessons', 'resume'])) return false;
    for (const [key, lesson] of Object.entries(value.lessons)) {
      if (!id(key) || !map(lesson) || !only(lesson, ['complete', 'quiz', 'answers'])) return false;
      if ('complete' in lesson && typeof lesson.complete !== 'boolean') return false;
      if ('quiz' in lesson && (!map(lesson.quiz) || !only(lesson.quiz, ['score', 'total']) || !Number.isInteger(lesson.quiz.score) || !Number.isInteger(lesson.quiz.total) || lesson.quiz.score < 0 || lesson.quiz.total < 1 || lesson.quiz.score > lesson.quiz.total)) return false;
      if ('answers' in lesson && (!map(lesson.answers) || !Object.entries(lesson.answers).every(([key, answer]) => id(key) && typeof answer === 'boolean'))) return false;
    }
    if ('resume' in value && (!map(value.resume) || !only(value.resume, ['lesson', 'action']) || !id(value.resume.lesson) || typeof value.resume.action !== 'string' || !value.resume.action.trim())) return false;
    return true;
  }
  function load(storage, key) {
    const store = {state: fresh(), raw: null, blocked: false, warning: ''};
    try {
      store.raw = storage.getItem(key);
      if (store.raw !== null) {
        const parsed = JSON.parse(store.raw);
        if (!valid(parsed)) throw Error('invalid progress');
        store.state = parsed;
      }
    } catch (_) { store.blocked = true; store.warning = 'Stored progress is invalid, unsupported, or unavailable. Automatic saving is blocked. Download the original backup if available, then explicitly reset to recover. Session actions remain in memory only.'; }
    store.save = function () {
      if (store.blocked) return false;
      if (!valid(store.state)) { store.blocked = true; store.warning = 'Session progress has an invalid shape; saving is blocked. Export a backup before resetting.'; return false; }
      try { storage.setItem(key, JSON.stringify(store.state)); return true; }
      catch (_) { store.warning = 'Browser storage is unavailable. Session progress is not saved; export before closing.'; return false; }
    };
    store.reset = function (confirmed) {
      if (!confirmed) return false;
      const empty = fresh();
      try { storage.setItem(key, JSON.stringify(empty)); }
      catch (_) { store.blocked = true; store.warning = 'Browser storage is unavailable; reset could not be saved. The original stored data has not been replaced.'; return false; }
      store.state = empty; store.raw = JSON.stringify(empty); store.blocked = false; store.warning = ''; return true;
    };
    return store;
  }
  const api = {valid, load};
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.CourseProgress = api;
})(typeof globalThis === 'undefined' ? this : globalThis);
