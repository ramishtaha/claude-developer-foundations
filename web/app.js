'use strict';
const KEY = 'claude-foundations-progress-v1';
const md = CourseMarkdown;
let storage;
try { storage = window.localStorage; } catch (_) { storage = {getItem() { throw Error('unavailable'); }, setItem() { throw Error('unavailable'); }}; }
const progress = CourseProgress.load(storage, KEY);
let state = progress.state;
let course;
let currentSources = [];
const status = document.getElementById('status');
function recovery() {
  document.getElementById('recovery').hidden = !progress.warning;
  document.getElementById('recovery-warning').textContent = progress.warning;
  document.getElementById('backup-raw').disabled = progress.raw === null;
}
recovery();
function node(tag, text, parent, cls) {
  const el = document.createElement(tag);
  if (text !== undefined) el.textContent = text;
  if (cls) el.className = cls;
  if (parent) parent.append(el);
  return el;
}
function rich(parent, text) { return md.render(node('div', undefined, parent, 'prose'), text, currentSources); }
function overview() {
  if (!course) return;
  const completed = course.lessons.filter(lesson => state.lessons[lesson.id]?.complete === true).length;
  const totalQuestions = course.lessons.reduce((count, lesson) => count + lesson.quiz.length, 0);
  const answered = course.lessons.reduce((count, lesson) => count + Object.keys(state.lessons[lesson.id]?.answers || {}).filter(id => lesson.quiz.some(q => q.id === id)).length, 0);
  document.getElementById('overview').textContent = `${completed}/${course.lessons.length} lessons self-reported complete · ${answered}/${totalQuestions} quiz questions attempted · ${new Set(course.lessons.map(lesson => lesson.module)).size} modules in this build. Supplemental checks do not complete main labs.`;
  const resume = document.getElementById('resume'); resume.replaceChildren();
  const lesson = course.lessons.find(lesson => lesson.id === state.resume?.lesson);
  if (lesson) { const a = node('a', 'Resume: ' + lesson.title, resume); a.href = '#' + lesson.id; node('span', ' — ' + state.resume.action, resume); }
}
function save() {
  status.textContent = progress.save() ? 'Progress saved in this browser.' : 'Progress is in memory only; saving is blocked or unavailable. See recovery notice and export before closing.';
  recovery(); overview();
}
function remember(lesson, action) { state.resume = {lesson: lesson.id, action}; save(); }
function lessonState(lesson) {
  const value = state.lessons[lesson.id];
  if (!value || typeof value !== 'object' || Array.isArray(value)) state.lessons[lesson.id] = {};
  return state.lessons[lesson.id];
}
function section(parent, title, text) {
  const sec = node('section', undefined, parent);
  node('h2', title, sec);
  if (text !== undefined) rich(sec, text);
  return sec;
}
function reveal(parent, title, text, lesson) {
  const detail = node('details', undefined, parent);
  node('summary', title, detail);
  rich(detail, text);
  detail.addEventListener('toggle', () => { if (detail.open) remember(lesson, title + '; next: explain the reasoning without looking.'); });
}
function render() {
  let id = '';
  try { id = decodeURIComponent(location.hash.slice(1)); } catch (_) { /* malformed fragments fall back safely */ }
  const lesson = course.lessons.find(item => item.id === id) || course.lessons[0];
  const main = document.getElementById('lesson'); main.replaceChildren();
  if (!lesson) { node('h2', 'No lessons published in this build', main); return; }
  currentSources = lesson.sources;
  document.title = lesson.title + ' — Claude Developer Foundations';
  const saved = lessonState(lesson);
  node('h2', lesson.title, main);
  node('p', `${lesson.module} · Full chapter estimate: ${lesson.estimated_minutes} minutes (includes depth and practice; not a time limit).`, main);
  const start = section(main, 'Start here — choose one finish line');
  node('p', 'Five-minute win: read the first outcome, make the prediction, and name one thing you expect to observe. Core mission: follow the specialized main lab for roughly 15–25 minutes. Deep chapter: open the theory when useful. Stop at any checkpoint; you do not need to finish the chapter today.', start);
  const nextAction = node('button', 'Save five-minute checkpoint', start); nextAction.type = 'button';
  nextAction.addEventListener('click', () => remember(lesson, 'Prediction checkpoint saved. Next: run the main lab baseline and inspect its evidence.'));
  const objectives = section(main, 'Objectives');
  const ol = node('ul', undefined, objectives); lesson.objectives.forEach(text => { const li = node('li', undefined, ol); md.appendInline(li, text, currentSources); });
  const pre = section(main, 'Prerequisites');
  if (!lesson.prerequisites.length) node('p', 'None.', pre);
  lesson.prerequisites.forEach(id => {
    const link = node('a', course.lessons.find(l => l.id === id).title, pre); link.href = '#' + id; node('br', undefined, pre);
  });
  const theory = section(main, 'Deep chapter — three interruptible chunks'); theory.id = 'theory';
  node('p', 'Expand one chunk or all of them. Course search includes closed theory. Print includes every theory chunk; hidden answers stay hidden unless you opened them.', theory);
  const expand = node('button', 'Expand all theory', theory); expand.type = 'button';
  const collapse = node('button', 'Collapse all theory', theory); collapse.type = 'button';
  const print = node('button', 'Print this chapter', theory); print.type = 'button'; print.addEventListener('click', () => window.print());
  md.chunks(lesson.theory_markdown).forEach((chunk, i) => {
    const detail = node('details', undefined, theory, 'theory-chunk');
    const summary = node('summary', undefined, detail); node('h3', `${i + 1}. ${chunk.title}`, summary);
    md.renderBlocks(node('div', undefined, detail, 'prose'), chunk.blocks, currentSources);
  });
  expand.addEventListener('click', () => theory.querySelectorAll('details').forEach(detail => { detail.open = true; }));
  collapse.addEventListener('click', () => theory.querySelectorAll('details').forEach(detail => { detail.open = false; }));
  if (document.getElementById('search').value.trim()) theory.querySelectorAll('details').forEach(detail => { detail.open = true; });
  section(main, 'Mental model', lesson.mental_model);
  section(main, 'Worked example', lesson.worked_example);
  const pred = section(main, 'Predict before revealing', lesson.prediction.prompt);
  reveal(pred, 'Reveal prediction answer', lesson.prediction.answer + '\n\n' + lesson.prediction.explanation, lesson);
  const lab = section(main, 'Main lab — specialized workbench'); lab.classList.add('main-lab');
  const mainLabLinked = ['baseline', 'perturbed'].every(variant => lesson.lab.steps.some(step => step.includes(`python -m workbench lab ${lesson.id} --variant ${variant}`)));
  if (!mainLabLinked) node('p', 'Integration warning: these authored steps do not yet link both specialized workbench variants. Supplemental-only instructions below are not a complete main lab. This lesson is not ready for release acceptance.', lab, 'integration-warning');
  node('p', 'Run the commands below in your local terminal from the stated directory. These steps are the main lesson lab, not the supplemental browser check. Local deterministic logic is real program execution, not a live model response. The static reader does not execute terminal commands.', lab);
  const steps = node('ol', undefined, lab); lesson.lab.steps.forEach(text => rich(node('li', undefined, steps), text));
  node('h3', 'Expected observations and checkpoints', lab); rich(lab, lesson.lab.expected_observation);
  node('h3', 'What transfers — and what does not', lab); rich(lab, lesson.lab.transfer_note);
  const exercises = section(main, 'Independent exercises');
  lesson.exercises.forEach((exercise, index) => {
    node('h3', 'Exercise ' + (index + 1), exercises); rich(exercises, exercise.prompt);
    exercise.hints.forEach((hint, i) => reveal(exercises, 'Hint ' + (i + 1), hint, lesson));
    reveal(exercises, 'Reveal solution', exercise.solution + '\n\n' + exercise.explanation, lesson);
  });
  const quizSection = section(main, 'Quiz');
  node('p', 'Select all correct options. Answers appear only after you submit each question. Saved attempts do not pre-reveal answers on reload. Scores are study feedback, not an official exam score.', quizSection);
  const answers = saved.answers && typeof saved.answers === 'object' && !Array.isArray(saved.answers) ? saved.answers : {};
  const quizProgress = node('p', '', quizSection); quizProgress.setAttribute('role', 'status');
  function quizCounter() {
    const ids = lesson.quiz.map(q => q.id);
    const attempted = ids.filter(id => Object.hasOwn(answers, id));
    quizProgress.textContent = `${attempted.length}/${ids.length} questions attempted; ${attempted.filter(id => answers[id] === true).length} correct on latest saved attempts.`;
  }
  quizCounter();
  lesson.quiz.forEach((q, index) => {
    const form = node('form', undefined, quizSection);
    const fieldset = node('fieldset', undefined, form); node('legend', `${index + 1}. ${q.stem}`, fieldset);
    const checks = q.options.map((option, i) => {
      const label = node('label', undefined, fieldset); const input = node('input', undefined, label); input.type = 'checkbox'; input.value = String(i);
      const span = node('span', undefined, label); md.appendInline(span, ' ' + option, currentSources); return input;
    });
    const submit = node('button', 'Submit answer', form); submit.type = 'submit';
    const feedback = node('div', undefined, form); feedback.setAttribute('role', 'status');
    form.addEventListener('submit', event => {
      event.preventDefault();
      const selected = checks.map((box, i) => box.checked ? i : -1).filter(i => i >= 0);
      if (!selected.length) { feedback.textContent = 'Choose at least one option before submitting.'; return; }
      const right = selected.length === q.correct.length && selected.every(i => q.correct.includes(i));
      feedback.replaceChildren(); node('p', right ? 'Correct.' : 'Not yet. Compare your reasoning below; you can retry.', feedback);
      node('p', 'Correct answer: ' + q.correct.map(i => `${i + 1}. ${q.options[i]}`).join('; '), feedback); rich(feedback, q.explanation);
      q.distractor_explanations.forEach((text, i) => { if (text) { node('h4', `Option ${i + 1}`, feedback); rich(feedback, text); } });
      answers[q.id] = right; saved.answers = answers;
      saved.quiz = {score: lesson.quiz.filter(item => answers[item.id] === true).length, total: lesson.quiz.length};
      quizCounter(); remember(lesson, `Question ${index + 1} submitted. Next: explain the feedback, then try a changed case.`);
    });
  });
  const supplemental = section(main, 'Supplemental concept check — not the main lab');
  node('p', 'This small authored browser simulation checks one concept only. It neither runs the specialized workbench commands nor marks a lab complete. No model request, no spend.', supplemental);
  const label = node('label', 'Fixture input: ', supplemental); const select = node('select', undefined, label);
  ['baseline', 'perturbed'].forEach(value => { const option = node('option', value, select); option.value = value; });
  const run = node('button', 'Run supplemental concept check', supplemental); run.type = 'button';
  const transcript = node('pre', 'Predict the outcome, then inspect either input variant.', supplemental, 'fixture-transcript'); transcript.setAttribute('aria-live', 'polite');
  run.addEventListener('click', () => { transcript.textContent = course.fixtures[lesson.lab.lab_id][select.value]; });
  const retrieval = section(main, 'Retrieval practice'); const prompts = node('ul', undefined, retrieval);
  lesson.retrieval_prompts.forEach(text => { const li = node('li', undefined, prompts); md.appendInline(li, text, currentSources); });
  const completion = section(main, 'Completion checklist');
  node('p', 'Check these only after attempting the main lab and explaining its evidence. Running the supplemental check alone is insufficient. No browser automation verifies your local terminal work.', completion);
  const items = lesson.completion_checklist.map(text => {
    const label = node('label', undefined, completion); const box = node('input', undefined, label); box.type = 'checkbox';
    box.checked = saved.complete === true; label.append(document.createTextNode(' ' + text)); return box;
  });
  const complete = node('button', 'Save self-reported completion', completion); complete.type = 'button';
  complete.addEventListener('click', () => {
    if (!items.every(item => item.checked)) { status.textContent = 'Check every completion item first.'; return; }
    saved.complete = true; remember(lesson, 'Self-reported checklist complete. Next: try an unaided transfer or the next lesson.');
  });
  const resetLesson = node('button', 'Reset this lesson progress', completion); resetLesson.type = 'button';
  resetLesson.addEventListener('click', () => {
    if (!window.confirm('Reset this lesson only? Export first to preserve a backup.')) return;
    delete state.lessons[lesson.id]; if (state.resume?.lesson === lesson.id) delete state.resume; save(); render();
  });
  const sources = section(main, 'Sources');
  lesson.sources.forEach(source => { const p = node('p', undefined, sources); const url = md.safeLink(source.url); if (url) { const a = node('a', source.title, p); a.href = url; a.rel = 'noreferrer noopener'; } else node('span', source.title, p); });
  if (lesson.next) { const a = node('a', 'Next lesson', main); a.href = '#' + lesson.next; }
  overview();
}
function search() {
  if (!course) return;
  const query = document.getElementById('search').value.trim().toLocaleLowerCase();
  const results = document.getElementById('search-results'); results.replaceChildren();
  const toc = document.getElementById('toc'); toc.replaceChildren();
  const matches = course.lessons.filter(lesson => JSON.stringify(lesson).toLocaleLowerCase().includes(query));
  matches.forEach(lesson => { const a = node('a', `${lesson.id} · ${lesson.title}`, toc); a.href = '#' + lesson.id; });
  if (query) {
    node('p', `${matches.length} matching lesson(s). Search includes closed theory, exercises and lab steps.`, results);
    matches.forEach(lesson => { const a = node('a', lesson.title, node('p', undefined, results)); a.href = '#' + lesson.id; a.addEventListener('click', () => { if (location.hash === '#' + lesson.id) render(); }); });
    document.querySelectorAll('.theory-chunk').forEach(detail => { detail.open = true; });
  }
}
document.getElementById('search').addEventListener('input', search);
function download(text, filename) {
  const blob = new Blob([text], {type: 'application/json'});
  const url = URL.createObjectURL(blob); const a = node('a', 'Download progress', document.body);
  a.href = url; a.download = filename; a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 1000);
}
document.getElementById('export').addEventListener('click', () => download(JSON.stringify(state, null, 2), 'course-progress.json'));
document.getElementById('backup-raw').addEventListener('click', () => { if (progress.raw !== null) download(progress.raw, 'course-progress-original-backup.json'); });
document.querySelector('.skip').addEventListener('click', event => { event.preventDefault(); const main = document.getElementById('lesson'); main.focus(); main.scrollIntoView(); });
document.getElementById('reset').addEventListener('click', () => {
  if (!window.confirm('Reset browser progress, replacing stored data? Download the original backup or session export first. CLI progress will not change.')) return;
  if (progress.reset(true)) { state = progress.state; status.textContent = 'Browser progress reset by your explicit confirmation.'; overview(); render(); }
  else status.textContent = 'Reset failed; the original stored data was not replaced.';
  recovery();
});
let printState = [];
window.addEventListener('beforeprint', () => { printState = [...document.querySelectorAll('.theory-chunk')].map(detail => [detail, detail.open]); printState.forEach(([detail]) => { detail.open = true; }); });
window.addEventListener('afterprint', () => printState.forEach(([detail, open]) => { detail.open = open; }));
fetch('course.json', {credentials: 'omit'}).then(response => { if (!response.ok) throw Error('HTTP'); return response.json(); }).then(data => {
  course = data; search();
  status.textContent = `${course.lessons.length} lessons in this build. No API requests are made by this reader.`;
  route(); window.addEventListener('hashchange', () => { route(); document.getElementById('lesson').focus(); });
}, () => { status.textContent = 'Could not load local course data. Build the reader, then serve site/ with python -m http.server --bind 127.0.0.1. Do not use file://.'; });
function route() {
  try { render(); }
  catch (_) { status.textContent = 'This lesson could not be rendered. Use another lesson or the CLI; this is not a network error.'; }
}
