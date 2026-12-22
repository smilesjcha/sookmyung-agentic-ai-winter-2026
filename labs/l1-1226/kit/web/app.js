// 문서나 모델이 만든 글은 모두 textContent로 넣습니다. innerHTML을 쓰면 글 속의 태그가 실행될 수 있습니다.
const $ = (id) => document.getElementById(id);
const LABEL = { answered: '문서에서 확인한 답', needs_human: '문서에서 확인하지 못함', done: '실행 완료', approval_required: '승인 필요', denied: '거절됨', step_limit: '단계 한도에서 멈춤', timeout: '시간 한도에서 멈춤' };
let last = null;

function add(parent, tag, text) {
  const node = document.createElement(tag);
  node.textContent = text;
  parent.append(node);
  return node;
}

async function ask(question, ticket) {
  const buttons = [...document.querySelectorAll('button')];
  buttons.forEach((b) => { b.disabled = true; });
  $('result').hidden = false;
  $('status').textContent = '찾는 중';
  $('answer').textContent = '';
  $('approval').hidden = true;
  $('citations').replaceChildren();
  $('trace').replaceChildren();
  try {
    const response = await fetch('/api/ask', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ question, ticket }) });
    if (!response.ok) throw new Error(`서버 응답 ${response.status}`);
    show(await response.json());
  } catch (error) {
    $('status').textContent = '연결하지 못함';
    $('answer').textContent = `${error.message}. 터미널에서 서버가 켜져 있는지 확인하세요.`;
  } finally {
    buttons.forEach((b) => { b.disabled = false; });
  }
}

function show(result) {
  last = result;
  $('status').textContent = LABEL[result.status] || result.status;
  $('answer').textContent = result.answer;
  if (result.pending) {
    add($('citations'), 'li', `${result.pending.name}: ${Object.values(result.pending.arguments).join(', ')}`);
    $('approval').hidden = false;
  }
  for (const item of result.citations) {
    const row = add($('citations'), 'li', '');
    add(row, 'b', item.id);
    add(row, 'span', item.quote);
  }
  for (const e of result.trace) add($('trace'), 'li', [e.event, e.name, e.source_ids?.join(', '), e.errors?.join(' / '), `${e.elapsed_ms}ms`].filter(Boolean).join(' · '));
}

$('form').addEventListener('submit', (event) => { event.preventDefault(); ask($('question').value); });
$('approve').addEventListener('click', () => ask(last.question, last.ticket));
$('reject').addEventListener('click', () => { $('result').hidden = true; $('question').focus(); });

fetch('/api/config').then((r) => r.json()).then((config) => {
  document.title = config.name;
  $('name').textContent = config.name;
  $('promise').textContent = config.promise;
  for (const sample of config.samples) add($('samples'), 'button', sample).onclick = (event) => { event.preventDefault(); $('question').value = sample; ask(sample); };
  $('footer').textContent = `문서 ${config.documents.length}건 · ${config.provider === 'mock' ? '정해진 규칙으로 답함 (AI 모델 아님)' : `${config.provider}로 답함`}`;
});
