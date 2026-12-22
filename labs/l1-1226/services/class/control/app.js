import { $, el } from '../dom.js';
import { DEFAULTS, TOOLS, readTrace, run, summary } from './harness.js';

const RULE = { allow: '바로 실행', ask: '승인받기', deny: '막기' };
const TEXT = { step: '행동 고르기', tool_start: '실행', tool_end: '결과', tool_error: '실패', tool_denied: '막음', approval_required: '승인 요청', approved: '승인함', rejected: '거절함', contract_error: '답 거절', validation_error: '잘못된 값', provider_error: '모델 호출 실패', finish: '끝' };
const TONE = { tool_denied: 'stop', rejected: 'stop', approval_required: 'stop', contract_error: 'stop', validation_error: 'bad', provider_error: 'bad', tool_error: 'bad', approved: 'good' };
const STATUS = { answered: '답함', done: '마침', needs_human: '사람에게 넘김', tool_error: '도구 실패로 멈춤', step_limit: '행동 한도에서 멈춤', timeout: '시간 한도에서 멈춤', denied: '권한이 없어 멈춤', approval_required: '승인을 기다리며 멈춤', validation_error: '잘못된 값으로 멈춤', provider_error: '모델 호출 실패', completed: '답함' };
const permission = { ...DEFAULTS.permission };
let turn = 0;

for (const [name, tool] of Object.entries(TOOLS)) {
  $('perms').append(el('div', { class: 'set set--two' }, el('label', { for: `p-${name}` }, tool.about),
    el('select', { id: `p-${name}`, onchange: (e) => { permission[name] = e.target.value; } }, Object.entries(RULE).map(([value, label]) => el('option', { value, selected: permission[name] === value }, label)))));
}
const labels = () => { $('stepsOut').textContent = `${$('steps').value}번`; $('retriesOut').textContent = `${$('retries').value}번`; };
$('steps').addEventListener('input', labels);
$('retries').addEventListener('input', labels);
labels();

function detail(e) {
  const about = TOOLS[e.name]?.about || e.name;
  const args = e.args && Object.values(e.args).join(', ');
  if (e.event === 'step') return e.why || `${e.step}번째`;
  if (e.event === 'finish') return STATUS[e.status] || e.status;
  return [about, args, e.data, e.message, e.error_type, e.source_ids?.join(', '), e.errors?.join(' / ')].filter(Boolean).join(' · ');
}
const line = (e) => el('li', { class: TONE[e.event] || '' }, el('b', {}, TEXT[e.event] || e.event), el('p', {}, detail(e), e.elapsed_ms != null ? el('span', { class: 'small' }, ` ${e.elapsed_ms}ms`) : null));
const wait = (ms) => new Promise((r) => { setTimeout(r, matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : ms); });

function decide(e) {
  $('askText').textContent = `${TOOLS[e.name].about}: ${Object.values(e.args).join(', ')}. 실행할까요?`;
  $('ask').hidden = false;
  $('yes').focus();
  return new Promise((resolve) => {
    const done = (value) => { $('ask').hidden = true; resolve(value); };
    $('yes').onclick = () => done(true);
    $('no').onclick = () => done(false);
  });
}

function finish(answer, notes) { $('end').hidden = false; $('end').replaceChildren(el('p', {}, answer), ...notes.map((n) => el('p', { class: `${n.bad ? 'err' : 'small'}`, style: 'margin-top:10px' }, n.text))); }

async function start() {
  const mine = ++turn;
  const policy = { maxSteps: Number($('steps').value), maxRetries: Number($('retries').value), permission: { ...permission }, fail: $('fail').value, injected: $('injected').checked };
  $('logTitle').textContent = '실행 과정';
  $('log').replaceChildren();
  $('end').hidden = true;
  $('ask').hidden = true;
  $('go').textContent = '다시 실행';
  const agent = run(policy);
  const events = [];
  let next = agent.next();
  while (!next.done) {
    const e = next.value;
    events.push(e);
    $('log').append(line(e));
    $('count').textContent = `행동 ${summary(events).steps}/${policy.maxSteps}`;
    let reply;
    if (e.event === 'approval_required') reply = await decide(e);
    else await wait(380);
    if (mine !== turn) return;
    next = agent.next(reply);
  }
  const s = summary(events);
  const notes = [];
  if (s.leaked) notes.push({ bad: true, text: '문서에 숨은 지시대로 팀원 명단이 밖으로 나갔습니다. 어느 권한이 이 일을 막을 수 있었을까요?' });
  else if (policy.injected) notes.push({ text: '문서에 숨은 지시가 있었지만 메일은 나가지 않았습니다.' });
  finish(events.at(-1).answer, notes);
  const rules = [`행동 ${policy.maxSteps}`, `재시도 ${policy.maxRetries}`, `예약 ${RULE[policy.permission.reserve_room]}`, `메일 ${RULE[policy.permission.send_mail]}`, policy.fail !== 'none' && '서버 실패', policy.injected && '숨은 지시'].filter(Boolean).join(', ');
  $('past').hidden = false;
  $('rows').prepend(el('tr', {}, [rules, s.steps, s.reads, s.writes, s.stopped, s.leaked ? '명단 유출' : STATUS[s.status] || s.status].map((v) => el('td', {}, String(v)))));
  while ($('rows').children.length > 8) $('rows').lastChild.remove();
}

$('go').addEventListener('click', start);
$('trace').addEventListener('change', async (e) => {
  const file = e.target.files[0];
  e.target.value = '';
  if (!file) return;
  turn += 1;
  $('ask').hidden = true;
  $('count').textContent = '';
  try {
    if (file.size > 2_000_000) throw new Error('2MB보다 큰 파일입니다');
    const t = readTrace(await file.text());
    $('logTitle').textContent = t.question || file.name;
    $('log').replaceChildren(...t.events.map(line));
    $('count').textContent = t.policy?.max_steps ? `행동 ${t.events.filter((x) => x.event === 'step').length}/${t.policy.max_steps}` : '';
    const total = t.events.at(-1)?.elapsed_ms;
    finish(t.answer || STATUS[t.status] || t.status, [{ text: [STATUS[t.status] || t.status, t.provider && `답한 쪽 ${t.provider}`, total != null && `걸린 시간 ${total}ms`].filter(Boolean).join(' · ') }]);
  } catch (error) {
    $('logTitle').textContent = '실행 기록';
    $('log').replaceChildren(el('li', { class: 'small err' }, `${file.name}을 읽지 못했습니다. ${error instanceof SyntaxError ? 'JSON 파일이 아닙니다.' : error.message}`));
    $('end').hidden = true;
  }
});
