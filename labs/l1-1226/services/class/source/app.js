import { $, el, download, paintSheet, pointAt } from '../dom.js';
import { answer, judge, splitDocument } from './find.js';

const SAMPLES = {
  'equipment-2025': '# 가상 캠퍼스 장비 대여 안내 2025년판 (교육용 합성 문서)\n\n## 대여 기간\n- 카메라와 삼각대는 한 번에 3일까지 빌릴 수 있습니다.\n- 노트북은 7일까지 빌릴 수 있습니다.\n\n## 연체\n- 하루 늦을 때마다 일주일 동안 대여할 수 없습니다.',
  'equipment-2026': '# 가상 캠퍼스 장비 대여 변경 공지 2026년 9월 (교육용 합성 문서)\n\n## 바뀐 점\n- 카메라 대여 기간이 5일로 늘었습니다.\n- 삼각대는 그대로 3일입니다.\n- 대여할 때 학생증을 맡기지 않아도 됩니다.',
  'study-room': '# 가상 캠퍼스 스터디룸 이용 규칙 (교육용 합성 문서)\n\n## 예약\n- 이용일 7일 전부터 예약할 수 있습니다.\n- 한 팀이 하루에 최대 3시간까지 쓸 수 있습니다.\n- 예약하고 15분 안에 오지 않으면 자동으로 취소됩니다.\n\n## 인원\n- 4인실은 2명부터, 8인실은 5명부터 예약할 수 있습니다.',
};
const START = [
  { id: 'N1', query: '스터디룸은 며칠 전부터 예약할 수 있어요?', status: 'answered', must: ['7일'] },
  { id: 'F1', query: '천문대 입장권 가격', status: 'needs_human', must: [] },
  { id: 'F2', query: '카메라 며칠까지 빌릴 수 있어요?', status: 'answered', must: ['5일'] },
];
let documents;
let tasks;
let passedBefore = {};
let last = '';
const options = () => ({ minimum: Number($('strict').value), synonyms: $('syn').checked });

function reset() {
  documents = Object.entries(SAMPLES).map(([name, text]) => splitDocument(name, text));
  tasks = START.map((t) => ({ ...t }));
  passedBefore = {};
  $('q').value = '카메라 며칠까지 빌릴 수 있어요?';
  $('sheet').hidden = true;
  refresh();
  ask();
}

function open(name, line, move = true) {
  const doc = documents.find((d) => d.name === name);
  if (!doc) return;
  $('sheet').hidden = false;
  paintSheet($('sheet'), doc.lines);
  pointAt($('sheet'), line ?? -1);
  document.querySelectorAll('#docs .pick').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.name === name)));
  if (move && line != null && matchMedia('(max-width: 60rem)').matches) $('sheet').scrollIntoView({ block: 'center' });
}

function marked(sentence) {
  const on = new Set();
  for (const g of sentence.matched || []) for (let i = sentence.text.toLowerCase().indexOf(g); i >= 0; i = sentence.text.toLowerCase().indexOf(g, i + 1)) for (let k = 0; k < g.length; k += 1) on.add(i + k);
  const out = [];
  [...sentence.text].forEach((ch, i) => { const hot = on.has(i); const prev = out.at(-1); if (prev?.hot === hot) prev.text += ch; else out.push({ hot, text: ch }); });
  return out.map((p) => p.hot ? el('mark', {}, p.text) : p.text);
}
const where = (s) => `${s.doc}${s.section ? ` · ${s.section}` : ''}${s.date ? ` · ${Math.floor(s.date / 100)}년${s.date % 100 ? ` ${s.date % 100}월` : ''}` : ''}`;
const card = (s, extra) => el('button', { type: 'button', class: 'pick', onclick: () => open(s.doc, s.line) }, el('span', {}, marked(s)), el('span', { class: 'small' }, where(s), extra ? ` · ${extra}` : ''));

function ask() {
  const question = $('q').value.trim();
  if (!question) return;
  last = question;
  const result = answer(question, documents, options());
  const out = [];
  if (result.status === 'needs_human') {
    out.push(el('div', {}, el('h2', {}, '문서에서 확인하지 못했습니다'), el('p', { class: 'small', style: 'margin-top:8px' }, result.near.length ? '가장 가까운 문장은 아래와 같지만, 질문의 답으로 보기에는 부족합니다.' : '겹치는 내용이 없습니다. 관련 문서를 추가하거나 담당자에게 물어보세요.'),
      result.near.length ? el('ul', { class: 'list' }, result.near.map((s) => el('li', {}, card(s)))) : null));
  } else {
    const clash = result.conflicts[0];
    const main = clash?.newer || result.hits[0];
    out.push(el('div', {}, el('p', { class: 'quote' }, ...marked(main)), el('p', { class: 'small', style: 'margin-top:8px' }, where(main))));
    if (clash) out.push(el('div', {}, el('h2', { class: 'note' }, `한 문서는 ${clash.values[0]}, 다른 문서는 ${clash.values[1]}입니다`),
      el('p', { class: 'small', style: 'margin-top:8px' }, clash.newer ? '날짜가 더 새로운 문서를 위에 두었습니다. 확정된 답인지 담당자에게 확인하세요.' : '어느 문서가 새로운지 알 수 없습니다. 담당자에게 확인하세요.'),
      el('div', { class: 'clash' }, card(clash.a, clash.newer === clash.a ? '더 새로움' : ''), card(clash.b, clash.newer === clash.b ? '더 새로움' : ''))));
    const rest = result.hits.filter((h) => h !== main && h !== clash?.a && h !== clash?.b);
    if (rest.length) out.push(el('div', {}, el('h3', {}, '함께 찾은 문장'), el('ul', { class: 'list' }, rest.map((s) => el('li', {}, card(s))))));
    open(main.doc, main.line, false);
  }
  const known = tasks.some((t) => t.query === question);
  out.push(el('button', { class: 'btn2', type: 'button', disabled: known, onclick: () => { addTask(question, result); } }, known ? '기준 문제에 있음' : '이 질문을 기준 문제로 남기기'));
  $('out').replaceChildren(...out);
}

function addTask(query, result) {
  const main = result.conflicts[0]?.newer || result.hits[0];
  const number = /\d[\d,.]*\s*[가-힣%]+?(?=까지|부터|로|은|는|이|가|입|[^가-힣]|$)/.exec(main?.text || '');
  tasks.push({ id: `T${tasks.length + 1}`, query, status: main ? 'answered' : 'needs_human', must: number ? [number[0]] : [], ...(main ? { source: main.doc } : {}) });
  refresh();
  ask();
}

function refresh() {
  $('strictOut').textContent = Number($('strict').value).toFixed(2);
  $('docs').replaceChildren(...documents.map((d) => el('li', { class: 'row row--between', style: 'flex-wrap:nowrap' },
    el('button', { class: 'pick', type: 'button', 'data-name': d.name, 'aria-pressed': 'false', onclick: () => open(d.name) }, d.name, el('span', { class: 'small' }, `문장 ${d.sentences.length}개`)),
    el('button', { class: 'btn2', type: 'button', 'aria-label': `${d.name} 빼기`, onclick: () => { documents = documents.filter((x) => x !== d); $('sheet').hidden = true; refresh(); ask(); } }, '빼기'))));
  if (!documents.length) $('docs').append(el('li', { class: 'small', style: 'padding:14px 8px' }, '문서가 없습니다. .md나 .txt 파일을 추가하세요.'));
  const now = {};
  $('tasks').replaceChildren(...tasks.map((t) => {
    const { passed, reasons } = judge(t, documents, options());
    now[t.id] = passed;
    const worse = !passed && passedBefore[t.id];
    return el('li', { class: 'task' }, el('span', { class: passed ? 'ok' : 'err' }, passed ? '통과' : '실패'),
      el('span', {}, t.query, reasons.length || worse ? el('span', { class: 'small' }, ` ${reasons.join(', ')}${worse ? ' (방금 전에는 통과)' : ''}`) : null),
      el('button', { class: 'btn2', type: 'button', 'aria-label': `${t.query} 지우기`, onclick: () => { tasks = tasks.filter((x) => x !== t); refresh(); if (last) ask(); } }, '지우기'));
  }));
  passedBefore = now;
}

const message = (text) => { $('message').textContent = text; };
$('form').addEventListener('submit', (e) => { e.preventDefault(); ask(); });
$('reset').addEventListener('click', () => { message(''); reset(); });
for (const id of ['strict', 'syn']) $(id).addEventListener('input', () => { refresh(); ask(); });
$('files').addEventListener('change', async (e) => {
  const skipped = [];
  for (const file of e.target.files) {
    if (file.size > 1_000_000 || !/\.(md|txt)$/i.test(file.name)) { skipped.push(file.name); continue; }
    const doc = splitDocument(file.name.replace(/\.(md|txt)$/i, ''), await file.text());
    documents = [...documents.filter((d) => d.name !== doc.name), doc];
  }
  e.target.value = '';
  message(skipped.length ? `열지 못한 파일: ${skipped.join(', ')}. 1MB 이하 .md, .txt만 읽습니다.` : '');
  refresh();
  ask();
});
$('golden').addEventListener('change', async (e) => {
  try {
    const rows = (await e.target.files[0].text()).split('\n').filter((l) => l.trim()).map((l) => JSON.parse(l));
    if (!rows.length || !rows.every((r) => typeof r.query === 'string' && (!r.must || Array.isArray(r.must)))) throw new Error();
    tasks = rows.map((r, i) => ({ ...r, id: String(r.id ?? `T${i + 1}`) }));
    passedBefore = {};
    message('');
    refresh();
  } catch { message('기준 문제 파일을 읽지 못했습니다. 한 줄에 JSON 하나씩, query가 있어야 합니다.'); }
  e.target.value = '';
});
$('save').addEventListener('click', () => download('golden.jsonl', tasks.map((t) => JSON.stringify(t)).join('\n') + '\n', 'application/jsonl'));
reset();
