import { $, el, download, paintSheet, pointAt } from '../dom.js';
import { dayNumber, parseNotice, toICS, weekday } from './parse.js';

const SAMPLE = `2026학년도 겨울 교내 창업 아이디어 공모 안내 (교육용 합성 공지)

1. 신청 자격
 - 재학생 2인 이상 팀 (휴학생은 팀원으로만 참여)
 - 같은 주제로 다른 공모전에서 상을 받은 팀은 제외

2. 신청 기간: 2027. 1. 4.(월) ~ 1. 8.(금) 17:00
 - 예산 소진 시 조기 마감될 수 있습니다.

3. 제출 서류
 - 참가 신청서, 아이디어 요약서(2쪽 이내)
 - 팀원 재학증명서
 - 시제품 영상 (해당자)

4. 발표 심사: 1월 13일(화) 오후 2시
5. 결과 발표: 1월 20일(수)
6. 시상식 일정은 추후 공지

문의: 가상 창업지원단 02-000-0000, startup@example.ac.kr`;
const KIND = { due: '마감', result: '발표', event: '일정' };
const today = () => new Date(Date.now() + 9 * 36e5).toISOString().slice(0, 10);
const say = (iso) => `${Number(iso.slice(5, 7))}월 ${Number(iso.slice(8))}일(${weekday(iso)})`;
let lines = [];

function source(line, ...inside) {
  if (line == null) return el('p', { style: 'padding:14px 8px;max-width:none' }, ...inside);
  return el('button', { class: 'pick', type: 'button', 'aria-pressed': 'false', onclick: (e) => {
    document.querySelectorAll('.pick').forEach((p) => p.setAttribute('aria-pressed', String(p === e.currentTarget)));
    pointAt($('sheet'), line);
    if (matchMedia('(max-width: 60rem)').matches) $('sheet').scrollIntoView({ block: 'start' });
  } }, ...inside);
}
const block = (title, list) => list.length ? el('div', {}, el('h2', {}, title), el('ul', { class: 'list' }, list.map((x) => el('li', {}, x)))) : null;

function show() {
  const text = $('notice').value;
  if (!text.trim()) { $('notice').focus(); return; }
  const now = today();
  const result = parseNotice(text, now);
  lines = text.replace(/\r/g, '').split('\n');
  paintSheet($('sheet'), lines);
  $('edit').hidden = true;
  $('read').hidden = false;

  const dates = result.items.map((item) => {
    const left = dayNumber(item.end) - dayNumber(now);
    const range = item.start && item.start !== item.end ? `${say(item.start)} – ${say(item.end)}` : say(item.end);
    return source(item.line, el('span', { class: `dday dday--${left < 0 ? 'past' : item.kind}` },
      el('b', {}, left === 0 ? '오늘' : left > 0 ? `D-${left}` : '지남'),
      el('strong', {}, item.label), el('span', { class: 'small' }, `${KIND[item.kind]} · ${range}${item.endTime ? ` ${item.endTime}` : ''}`)));
  });
  const docs = result.docs.map((doc, i) => el('div', { class: 'doc' }, el('input', { type: 'checkbox', id: `d${i}` }), el('label', { for: `d${i}` }, doc.name + (doc.optional && !/해당자/.test(doc.name) ? ' (해당자)' : '')),
    el('button', { class: 'btn2', type: 'button', onclick: () => pointAt($('sheet'), doc.line), 'aria-label': `${doc.name} 원문 보기` }, '원문')));
  const save = result.items.length ? el('div', { class: 'row' },
    el('button', { class: 'btn2 btn2--main', type: 'button', onclick: () => download('마감표.ics', toICS(result), 'text/calendar;charset=utf-8') }, '달력 파일로 받기'),
    el('button', { class: 'btn2', type: 'button', onclick: async (e) => {
      const button = e.currentTarget;
      const body = [result.title, ...result.items.map((i) => `${KIND[i.kind]} ${i.end} ${i.endTime || ''} ${i.label}`.replace(/\s+/g, ' ')), ...result.docs.map((d) => `[ ] ${d.name}`)].join('\n');
      try { await navigator.clipboard.writeText(body); button.textContent = '복사했습니다'; } catch { button.textContent = '복사하지 못했습니다'; }
      setTimeout(() => { button.textContent = '글로 복사'; }, 1800);
    } }, '글로 복사')) : null;
  $('out').replaceChildren(...[
    block('다시 확인할 곳', result.checks.map((c) => source(c.line, el('span', { class: `note${c.serious ? ' note--serious' : ''}` }, c.text)))),
    block('날짜', dates), save, block('낼 서류', docs),
    block('자격', result.who.map((w) => source(w.line, w.text))),
    block('문의', result.contacts.map((c) => source(c.line, `${c.kind} ${c.value}`))),
  ].filter(Boolean));
  if (!$('out').children.length) $('out').append(el('p', {}, '날짜나 서류를 찾지 못했습니다. 공지의 글자 부분을 붙여 넣었는지 확인하세요.'));
}

$('sample').addEventListener('click', () => { $('notice').value = SAMPLE; show(); });
$('go').addEventListener('click', show);
$('back').addEventListener('click', () => { $('edit').hidden = false; $('read').hidden = true; $('notice').focus(); });
