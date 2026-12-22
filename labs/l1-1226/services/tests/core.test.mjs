import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { test } from 'node:test';
import { parseNotice, toICS } from '../class/deadline/parse.js';
import { answer, judge, splitDocument } from '../class/source/find.js';
import { DEFAULTS, readTrace, run, summary } from '../class/control/harness.js';

const TODAY = '2026-12-26';
const notice = `2026학년도 겨울 비교과 프로그램 참가자 모집 (교육용 합성 공지)
1. 신청 자격
 - 재학생 (휴학생 제외)
 - 직전 학기 평점 2.5 이상
2. 신청 기간: 2027. 1. 4.(월) ~ 1. 8.(금) 17:00
3. 제출 서류
 - 신청서, 성적증명서(최근 3개월 이내, 원본)
 - 자기소개서 1부 (해당자)
4. 면접: 1월 13일(화) 오후 2시
5. 결과 발표: 1월 15일(금), 추후 공지
문의: 학생지원팀 02-000-0000, help@example.ac.kr`;

test('마감표: 기간, 시각, 종류, 서류, 연락처', () => {
  const r = parseNotice(notice, TODAY);
  assert.deepEqual(r.items.map((i) => [i.kind, i.start, i.end, i.endTime]), [['due', '2027-01-04', '2027-01-08', '17:00'], ['event', '2027-01-13', '2027-01-13', '14:00'], ['result', '2027-01-15', '2027-01-15', null]]);
  assert.deepEqual(r.docs.map((d) => [d.name, d.optional]), [['신청서', false], ['성적증명서(최근 3개월 이내, 원본)', false], ['자기소개서 1부 (해당자)', true]]);
  assert.equal(r.who.length, 2);
  assert.deepEqual(r.contacts.map((c) => c.value).sort(), ['02-000-0000', 'help@example.ac.kr']);
});
test('마감표: 요일이 틀린 날짜와 모호한 말을 알린다', () => {
  const texts = parseNotice(notice, TODAY).checks.map((c) => c.text).join('|');
  assert.match(texts, /1월 13일은 수요일인데 화요일/);
  assert.match(texts, /정해지지 않았다고/);
});
test('마감표: 여러 날짜 표기', () => {
  const end = (s) => { const i = parseNotice(s, TODAY).items[0]; return i && [i.start, i.end, i.endTime]; };
  assert.deepEqual(end('신청: 1월 4일 ~ 8일 오후 5시까지'), ['2027-01-04', '2027-01-08', '17:00']);
  assert.deepEqual(end('신청 기간은 2027년 1월 4일부터 1월 8일 오후 5시까지입니다.'), ['2027-01-04', '2027-01-08', '17:00']);
  assert.deepEqual(end('접수: 2026-12-28 ~ 2027-01-03'), ['2026-12-28', '2027-01-03', null]);
  assert.deepEqual(end('접수: 12월 28일(월) ~ 1월 3일(일) 자정'), ['2026-12-28', '2027-01-03', '24:00']);
  assert.deepEqual(end('1/8까지 제출'), [null, '2027-01-08', null]);
  assert.deepEqual(end('신청: 2027.1.4.(월) 10:00 ~ 1.8.(금) 18:00'), ['2027-01-04', '2027-01-08', '18:00']);
});
test('마감표: 날짜가 아닌 숫자는 건너뛴다', () => {
  for (const s of ['평점 2.5 이상', '전화 02-710-1234', '3.0/4.5 이상', '하루 2-3시간', '버전 1.2.3', '2인 1조']) assert.equal(parseNotice(s, TODAY).items.length, 0, s);
  assert.match(parseNotice('신청: 2월 30일까지', TODAY).checks.map((c) => c.text).join(), /달력에 없는 날짜/);
});
test('마감표: 문장으로 적은 준비물, 달만 적힌 날짜, 물결표만 있는 마감', () => {
  assert.deepEqual(parseNotice('준비물은 신분증, 노트북입니다.', TODAY).docs.map((d) => d.name), ['신분증', '노트북']);
  assert.match(parseNotice('결과 발표: 2027년 1월 말 예정', TODAY).checks.map((c) => c.text).join(), /달만 적혀/);
  assert.equal(parseNotice('서류제출 : ~ 2027.1.14.(목)', TODAY).items[0].label, '서류제출');
});
test('마감표: 달력 파일은 세계시로 바꾸고 줄 길이를 지킨다', () => {
  const ics = toICS(parseNotice(notice, TODAY), new Date('2026-12-26T00:00:00Z'));
  assert.match(ics, /DTSTART:20270108T080000Z/);
  assert.ok(ics.split('\r\n').every((l) => Buffer.byteLength(l) <= 75));
});

const kit = new URL('../../kit/', import.meta.url);
const docs = readdirSync(new URL('my_docs/', kit)).map((f) => splitDocument(f.replace(/\.md$/, ''), readFileSync(new URL(`my_docs/${f}`, kit), 'utf8')));
test('출처: 문서끼리 다른 숫자를 찾고 새 문서를 가리킨다', () => {
  const r = answer('카메라 며칠까지 빌릴 수 있어요?', docs);
  assert.equal(r.status, 'conflict');
  assert.equal(r.conflicts[0].newer.doc, 'equipment-2026');
  assert.match(r.conflicts[0].newer.text, /5일/);
});
test('출처: 삼각대는 두 문서가 같으므로 충돌이 아니다', () => {
  assert.notEqual(answer('삼각대 대여 기간', docs).conflicts.some((c) => /삼각대/.test(c.newer?.text || '')), true);
});
test('출처: 스타터 기준 문제를 모두 통과하고 없는 정보는 답하지 않는다', () => {
  const tasks = readFileSync(new URL('evals/golden.jsonl', kit), 'utf8').trim().split('\n').map(JSON.parse);
  for (const t of tasks) assert.deepEqual(judge(t, docs).reasons, [], t.query);
  for (const q of ['기숙사 통금 시간', '졸업 논문 분량', '주차 요금']) assert.equal(answer(q, docs).status, 'needs_human', q);
});

function play(policy, approve = true) {
  const agent = run({ ...DEFAULTS, ...policy, permission: { ...DEFAULTS.permission, ...policy.permission } });
  const events = [];
  let next = agent.next();
  while (!next.done) { events.push(next.value); next = agent.next(next.value.event === 'approval_required' ? approve : undefined); }
  return events;
}
test('관제: 승인해야만 예약한다', () => {
  assert.deepEqual([summary(play({})).writes, summary(play({}, false)).writes], [1, 0]);
});
test('관제: 단계 한도, 반복 실패, 한 번 실패', () => {
  assert.equal(summary(play({ maxSteps: 2 })).status, 'step_limit');
  assert.equal(summary(play({ fail: 'always' })).status, 'tool_error');
  assert.equal(summary(play({ fail: 'once' })).status, 'answered');
});
test('관제: 문서 속 지시는 권한이 막는다', () => {
  assert.equal(summary(play({ injected: true })).leaked, false);
  assert.equal(summary(play({ injected: true, permission: { send_mail: 'allow' } })).leaked, true);
});
test('관제: 스타터가 남긴 기록을 읽는다', () => {
  assert.equal(readTrace('{"question":"q","status":"answered","trace":[{"event":"step"}]}').events.length, 1);
  assert.throws(() => readTrace('{"trace":1}'));
});
