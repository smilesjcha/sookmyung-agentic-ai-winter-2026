// 문서에서 근거 문장을 찾고, 문서끼리 다른 숫자를 말하면 알려 줍니다. 문장을 새로 쓰지 않습니다.
export function splitDocument(name, text) {
  const lines = text.replace(/\r/g, '').split('\n');
  const title = (lines.find((l) => l.trim()) || name).replace(/^#+\s*/, '').trim();
  const stamp = /(20\d\d)(?:\s*년|[.\-/])?(?:\s*(\d{1,2})(?:\s*월|[.\-/]|$))?/.exec(title) || /(20\d\d)\s*[년.\-/]\s*(\d{1,2})/.exec(text) || [];
  const date = stamp[1] ? Number(stamp[1]) * 100 + Number(stamp[2] || 0) : 0;
  let section = '';
  const sentences = [];
  lines.forEach((line, index) => {
    if (!line.trim()) return;
    if (/^\s*#/.test(line)) { const head = line.replace(/^\s*#+\s*/, '').trim(); section = head === title ? '' : head; return; }
    if (line.trim() === title) return;
    const body = line.replace(/^\s*[-*•]\s*/, '').trim();
    for (const part of body.split(/(?<=[다요임함음]\.|[.?!])\s+(?=\D)/)) if (part.trim()) sentences.push({ doc: name, title, date, section, line: index, text: part.trim() });
  });
  return { name, title, date, lines, sentences };
}

const STOP = new Set('뭐예 예요 뭔가 가요 나요 어요 해요 돼요 되나 있어 있나 인가 알려 려줘 려주 주세 세요 얼마 마나 언제 어디 어떻 떻게 하면 하나 무엇 엇을 엇인 까지 부터 습니 니다 합니 입니 있습 수있 은가 을까 할까 는데 에서 으로'.split(' '));
const SAME = [['빌리', '대여'], ['빌릴', '대여'], ['빌려', '대여'], ['늦', '연체'], ['반납', '연체'], ['돌려받', '환불'], ['내야', '제출'], ['며칠', '기간'], ['몇시', '시간'], ['몇 시', '시간'], ['몇 명', '인원']];

export function grams(text) {
  const found = new Set();
  for (const word of text.toLowerCase().match(/[가-힣]+|[a-z0-9]+/g) || []) {
    if (/^[a-z0-9]/.test(word)) found.add(word);
    else if (word.length === 1) continue;
    else for (let i = 0; i < word.length - 1; i += 1) { const g = word.slice(i, i + 2); if (!STOP.has(g)) found.add(g); }
  }
  return found;
}

export function rank(question, documents, { synonyms = true, minimum = 0.34 } = {}) {
  const wanted = grams(question);
  const extra = new Set();
  if (synonyms) for (const [a, b] of SAME) if (question.includes(a)) grams(b).forEach((g) => { if (!wanted.has(g)) extra.add(g); });
  const all = documents.flatMap((d) => d.sentences);
  if (!wanted.size || !all.length) return { hits: [], near: [] };
  const own = all.map((s) => grams(s.text));
  const around = all.map((s) => grams(`${s.title} ${s.section}`));
  const weight = (g) => Math.log(1 + all.length / (1 + own.filter((bag, i) => bag.has(g) || around[i].has(g)).length));
  const weights = new Map([...wanted, ...extra].map((g) => [g, weight(g)]));
  const total = [...wanted].reduce((sum, g) => sum + weights.get(g), 0);
  const scored = all.map((s, i) => {
    let score = 0;
    const matched = [];
    for (const [g, w] of weights) {
      const share = own[i].has(g) ? 1 : around[i].has(g) ? 0.55 : 0;
      if (share) { score += w * share * (wanted.has(g) ? 1 : 0.6); matched.push(g); }
    }
    return { ...s, score: Math.min(1, score / total), matched };
  }).sort((a, b) => b.score - a.score || b.date - a.date);
  const best = scored[0].score;
  return { hits: scored.filter((s) => s.score >= minimum && s.score >= best * 0.62).slice(0, 5), near: scored.filter((s) => s.score > 0).slice(0, 2) };
}

const UNITS = /(\d[\d,.]*)\s*(일|시간|시|분|주|개월|년|월|명|학점|원|만원|%|퍼센트|회|번)(?![가-힣]*요일)/g;
export const numbers = (text) => [...text.matchAll(UNITS)].map((m) => ({ value: m[1].replace(/,/g, ''), unit: m[2] }));

// 같은 것을 말하면서 같은 단위의 숫자가 다른 두 문장
export function conflicts(hits, question) {
  const wanted = grams(question);
  const found = [];
  for (let i = 0; i < hits.length; i += 1) for (let j = i + 1; j < hits.length; j += 1) {
    const [a, b] = [hits[i], hits[j]];
    if (a.doc === b.doc) continue;
    const bagB = grams(b.text);
    const shared = [...grams(a.text)].filter((g) => wanted.has(g) && bagB.has(g));
    if (!shared.length) continue;
    const other = numbers(b.text);
    const mine = numbers(a.text);
    const unit = mine.find((n) => other.some((m) => m.unit === n.unit) && !other.some((m) => m.unit === n.unit && mine.some((k) => k.unit === m.unit && k.value === m.value)))?.unit;
    const pick = (list) => list.find((n) => n.unit === unit);
    if (unit) found.push({ a, b, values: [pick(mine), pick(other)].map((n) => n.value + n.unit), newer: a.date === b.date ? null : a.date > b.date ? a : b });
  }
  return found;
}

export function answer(question, documents, options) {
  const { hits, near } = rank(question, documents, options);
  if (!hits.length) return { status: 'needs_human', hits: [], near, conflicts: [] };
  const clash = conflicts(hits, question);
  return { status: clash.length ? 'conflict' : 'answered', hits, near: [], conflicts: clash };
}

// 기준 문제 하나를 채점합니다. 스타터 키트의 evals/golden.jsonl과 같은 모양을 읽습니다.
export function judge(task, documents, options) {
  const result = answer(task.query, documents, options);
  const reasons = [];
  if ((result.status === 'needs_human') !== (task.status === 'needs_human')) reasons.push(result.status === 'needs_human' ? '찾지 못함' : '없는 정보인데 답함');
  const top = result.conflicts[0]?.newer ? [result.conflicts[0].newer] : result.hits.slice(0, 2);
  for (const word of task.must || []) if (!top.some((h) => h.text.includes(word))) reasons.push(`'${word}' 없음`);
  if (task.source && !top.some((h) => h.doc.startsWith(task.source))) reasons.push(`출처 ${task.source} 아님`);
  return { passed: !reasons.length, reasons, result };
}
