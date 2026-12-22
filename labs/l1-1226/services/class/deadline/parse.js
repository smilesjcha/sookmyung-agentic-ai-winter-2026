// 공지 글에서 날짜, 서류, 자격, 연락처를 뽑습니다. 항목마다 근거가 된 줄 번호를 함께 돌려줍니다.
const DAYS = '일월화수목금토';
const DATE = /(?<![\d.\-/])(?:(20\d\d)\s*(?:년|[.\-/])\s*)?(\d{1,2})\s*(월|[.\-/])\s*(\d{1,2})(?!\d|\.\d)\s*일?\.?\s*(?:\(\s*([월화수목금토일])(?:요일)?\s*\))?/g;
const DAY_ONLY = /^(\d{1,2})\s*(?:일\.?|\.)\s*(?:\(\s*([월화수목금토일])(?:요일)?\s*\))?/;
const TIME = /^[\s,]*(?:(오전|오후|낮|밤)\s*)?(?:(\d{1,2})\s*(?:시(?!간)\s*(?:(\d{1,2})\s*분)?|:\s*(\d{2}))|(정오|자정))/;
const JOIN = /^\s*(?:부터|에서)?\s*(?:~|∼|〜|–|—|-|부터)?\s*$/;
const VAGUE = [
  [/\d{1,2}\s*월\s*(?:초|중순|말|중(?![가-힣]))/, '정확한 날짜 없이 달만 적혀 있습니다'],
  [/추후|별도\s*(?:공지|안내)|미정/, '날짜나 내용이 아직 정해지지 않았다고 적혀 있습니다'],
  [/선착순|조기\s*마감|소진/, '마감일 전에 끝날 수 있습니다'],
  [/변경될\s*수|변동될\s*수/, '일정이 바뀔 수 있다고 적혀 있습니다'],
];
const SECTIONS = [
  ['docs', /(?:제출|구비|필요|첨부)\s*서류|^서류|제출물|준비물/],
  ['who', /자격|대상|지원\s*조건|신청\s*조건/],
  ['contact', /문의|연락처|담당/],
  ['how', /방법|접수처|제출처|장소/],
];

const pad = (n) => String(n).padStart(2, '0');
const valid = (y, m, d) => { const t = new Date(Date.UTC(y, m - 1, d)); return t.getUTCMonth() === m - 1 && t.getUTCDate() === d; };
export const dayNumber = (iso) => Math.round(Date.parse(`${iso}T00:00:00Z`) / 864e5);
export const weekday = (iso) => DAYS[new Date(`${iso}T00:00:00Z`).getUTCDay()];

function readTime(rest) {
  const m = TIME.exec(rest);
  if (!m) return null;
  if (m[5]) return { time: m[5] === '정오' ? '12:00' : '24:00', length: m[0].length };
  let hour = Number(m[2]);
  const minute = Number(m[3] || m[4] || 0);
  if (hour > 24 || minute > 59) return null;
  let guessed = false;
  if ((m[1] === '오후' || m[1] === '밤' || m[1] === '낮') && hour < 12 && !(m[1] === '낮' && hour > 6)) hour += 12;
  else if (m[1] === '오전' && hour === 12) hour = 0;
  else if (!m[1] && !m[4] && hour >= 1 && hour <= 7) { hour += 12; guessed = true; }
  return { time: `${pad(hour)}:${pad(minute)}`, length: m[0].length, guessed };
}

function datesIn(line) {
  const found = [];
  for (const m of line.matchAll(DATE)) {
    const [whole, year, month, mark, day, named] = m;
    const after = line.slice(m.index + whole.length);
    const before = line.slice(0, m.index);
    const sure = year || mark === '월' || named || /^\s*(?:까지|부터|~)/.test(after) || /[~∼〜]\s*$/.test(before);
    if (!sure || (!year && mark === '-') || (!year && mark !== '월' && /(?:평점|학점|성적)[^\d]*$/.test(before))) continue;
    if (!valid(Number(year) || 2028, Number(month), Number(day))) { found.push({ bad: whole.trim() }); continue; }
    found.push({ at: m.index, end: m.index + whole.length, year: Number(year) || null, month: Number(month), day: Number(day), named });
  }
  const dates = found.filter((d) => !d.bad);
  for (const d of dates) {
    const t = readTime(line.slice(d.end));
    if (t) { d.time = t.time; d.guessedTime = t.guessed; d.end += t.length; }
  }
  return { dates, bad: found.filter((d) => d.bad).map((d) => d.bad) };
}

// 'A부터 B까지'를 하나의 기간으로 묶습니다. '4일 ~ 8일'처럼 뒤쪽에 달이 없어도 읽습니다.
function pairUp(line, dates) {
  const spans = [];
  for (let i = 0; i < dates.length; i += 1) {
    const a = dates[i];
    const b = dates[i + 1];
    const gap = b && line.slice(a.end, b.at);
    if (b && JOIN.test(gap) && gap.trim()) { spans.push({ start: a, end: b }); i += 1; continue; }
    const tail = /^\s*(?:부터|~|∼|〜|–|—|-)\s*/.exec(line.slice(a.end));
    const from = tail && a.end + tail[0].length;
    const only = tail && DAY_ONLY.exec(line.slice(from));
    if (only && valid(a.year || 2028, a.month, Number(only[1]))) {
      const end = { year: null, month: a.month, day: Number(only[1]), named: only[2], at: from, end: from + only[0].length };
      const t = readTime(line.slice(end.end));
      if (t) { end.time = t.time; end.guessedTime = t.guessed; end.end += t.length; }
      spans.push({ start: a, end });
    } else if (/^\s*까지/.test(line.slice(a.end)) || /까지/.test(line.slice(a.end, a.end + 6))) spans.push({ start: null, end: a });
    else spans.push({ start: a, end: a });
  }
  return spans;
}

const clean = (s) => s.replace(/^[\s\-*•·■□▪◆◇○●▶▷※#>]+|^\s*(?:\d{1,2}|[가-하])[.)]\s+|[\s:：\-|~∼〜]+$/g, '').replace(/^\s*(?:\d{1,2}|[가-하])[.)]\s+/, '').trim();

function headingOf(line) {
  const text = clean(line).replace(/^\[(.+)\]$/, '$1');
  const spoken = /^((?:제출\s*|구비\s*)?(?:서류|준비물|제출물))(?:은|는)\s+(.+)$/.exec(text);
  if (spoken) return { label: spoken[1], type: 'docs', rest: spoken[2], inline: true };
  const colon = /^([^:：]{2,14})\s*[:：]\s*(.+)$/.exec(text);
  const label = colon ? colon[1].trim() : text;
  const marked = /^\s*(?:#|■|□|◆|◇|▶|\[|\d{1,2}[.)]\s|[가-하][.)]\s)/.test(line);
  const type = SECTIONS.find(([, re]) => re.test(label))?.[0];
  if (colon) return { label, type: type || 'other', rest: colon[2], inline: true };
  if (label.length <= 18 && (marked || type) && !/[.다요]$/.test(label) && !/\d{1,2}월/.test(label)) return { label, type: type || 'other', rest: '' };
  return null;
}

function splitDocs(text) {
  const body = clean(text).replace(/(?:을|를)?\s*(?:모두\s*)?(?:제출|첨부|준비|냅니다|내야|내면|올립니다|업로드).*$/, '').replace(/(?:입니다|이에요|예요)\.?$/, '');
  return body.split(/\s*[,、]\s*(?![^()]*\))|\s+및\s+(?![^()]*\))/).map(clean).filter((s) => s.length > 1 && s.length < 50);
}

export function parseNotice(text, today) {
  const lines = text.replace(/\r/g, '').split('\n');
  const items = [];
  const docs = [];
  const who = [];
  const contacts = [];
  const checks = [];
  const raw = [];
  let section = { type: 'other', label: '' };
  const title = clean(lines.find((l) => l.trim()) || '');

  lines.forEach((line, index) => {
    if (!line.trim()) return;
    const head = headingOf(line);
    if (head) section = head;
    const content = head ? head.rest : line;
    const { dates, bad } = datesIn(line);
    bad.forEach((b) => checks.push({ line: index, text: `달력에 없는 날짜: ${b}` }));
    for (const span of pairUp(line, dates)) raw.push({ ...span, line: index, section });
    if (content.trim() && !dates.length) {
      if (section.type === 'docs') for (const name of splitDocs(content)) docs.push({ name, optional: /해당자|해당\s*시|선택/.test(content), line: index });
      if (section.type === 'who') who.push({ text: clean(content), line: index });
    }
    for (const m of line.matchAll(/[\w.+-]+@[\w-]+(?:\.[\w-]+)+/g)) contacts.push({ kind: '메일', value: m[0], line: index });
    for (const m of line.matchAll(/(?<![\d-])0\d{1,2}[-)\s]\s?\d{3,4}-\d{4}(?!\d)/g)) contacts.push({ kind: '전화', value: m[0], line: index });
    for (const m of line.matchAll(/https?:\/\/[^\s)<>"']+/g)) contacts.push({ kind: '주소', value: m[0], line: index });
    for (const [re, note] of VAGUE) if (re.test(line)) checks.push({ line: index, text: note });
  });

  const first = raw.flatMap((r) => [r.start, r.end]).find((d) => d?.year);
  const anchor = first ? `${first.year}-${pad(first.month)}-${pad(first.day)}` : today;
  const guessYear = (d) => [-1, 0, 1].map((k) => Number(anchor.slice(0, 4)) + k).filter((y) => valid(y, d.month, d.day))
    .sort((a, b) => Math.abs(dayNumber(`${a}-${pad(d.month)}-${pad(d.day)}`) - dayNumber(anchor)) - Math.abs(dayNumber(`${b}-${pad(d.month)}-${pad(d.day)}`) - dayNumber(anchor)))[0];
  const settle = (d, line, base) => {
    let year = d.year;
    if (!year && base) year = `${base.slice(0, 4)}-${pad(d.month)}-${pad(d.day)}` < base ? Number(base.slice(0, 4)) + 1 : Number(base.slice(0, 4));
    else if (!year) { year = guessYear(d); if (!first) checks.push({ line, text: `연도가 없어 ${year}년으로 보았습니다` }); }
    const iso = `${year}-${pad(d.month)}-${pad(d.day)}`;
    if (!valid(year, d.month, d.day)) checks.push({ line, text: `달력에 없는 날짜: ${iso}` });
    else if (d.named && weekday(iso) !== d.named) checks.push({ line, text: `${d.month}월 ${d.day}일은 ${weekday(iso)}요일인데 ${d.named}요일로 적혀 있습니다`, serious: true });
    if (d.guessedTime) checks.push({ line, text: `오전·오후 표시가 없어 ${d.time}로 보았습니다` });
    return iso;
  };

  for (const r of raw) {
    const start = r.start && settle(r.start, r.line);
    const same = r.start === r.end;
    const end = same ? start : settle(r.end, r.line, start);
    const before = clean(lines[r.line].slice(0, (r.start || r.end).at)).replace(/(?:은|는|이|가)$/, '');
    const label = (before && before.length <= 30 ? before : '') || r.section.label || title;
    const hint = `${label} ${r.section.label}`;
    const tail = lines[r.line].slice(r.end.end);
    const kind = /결과|합격|선정|통보|발표$/.test(label) ? 'result'
      : /신청|접수|제출|모집|지원|등록|납부|마감|예약/.test(hint) || /^\s*까지/.test(tail) ? 'due' : 'event';
    items.push({ kind, label, start: same && kind !== 'due' ? start : r.start ? start : null, end, startTime: same ? null : r.start?.time || null, endTime: r.end.time || null, line: r.line });
  }
  items.sort((a, b) => (a.end + (a.endTime || '24:00')).localeCompare(b.end + (b.endTime || '24:00')));
  if (text.trim() && !items.some((i) => i.kind === 'due')) checks.unshift({ line: null, text: '마감일을 찾지 못했습니다. 원문을 직접 확인하세요', serious: true });
  for (const i of items) if (i.kind === 'due' && dayNumber(i.end) < dayNumber(today)) checks.push({ line: i.line, text: `이미 지난 마감입니다: ${i.label}` });
  const unique = (list, key) => list.filter((x, i) => list.findIndex((y) => key(y) === key(x)) === i);
  return { title, items, docs: unique(docs, (d) => d.name), who, contacts: unique(contacts, (c) => c.value), checks: unique(checks, (c) => `${c.line}${c.text}`) };
}

// 달력 파일(.ics). 시각은 한국시간을 세계시로 바꿔 적습니다.
export function toICS(result, stamp = new Date()) {
  const esc = (s) => s.replace(/[\;,]/g, (c) => `\\${c}`).replace(/\n/g, '\\n');
  const basic = (iso) => iso.replace(/-/g, '');
  const next = (iso) => new Date(Date.parse(`${iso}T00:00:00Z`) + 864e5).toISOString().slice(0, 10);
  const utc = (iso, time) => { const [h, m] = time.split(':').map(Number); return new Date(Date.parse(`${iso}T00:00:00Z`) + (h - 9) * 36e5 + m * 6e4).toISOString().replace(/[-:]|\.\d+/g, ''); };
  const fold = (line) => { const out = []; let now = ''; let size = 0; for (const ch of line) { const n = new TextEncoder().encode(ch).length; if (size + n > 73) { out.push(now); now = ' '; size = 1; } now += ch; size += n; } return [...out, now].join('\r\n'); };
  const name = { due: '마감', result: '발표', event: '일정' };
  const events = result.items.flatMap((item, i) => {
    const from = item.kind === 'due' ? item.end : item.start || item.end;
    const when = item.endTime && (item.kind === 'due' || from === item.end)
      ? [`DTSTART:${utc(item.end, item.endTime)}`, `DTEND:${utc(item.end, item.endTime)}`]
      : [`DTSTART;VALUE=DATE:${basic(from)}`, `DTEND;VALUE=DATE:${basic(next(item.end))}`];
    return ['BEGIN:VEVENT', `UID:${basic(item.end)}-${i}-${stamp.getTime()}@chachalabs.ai`, `DTSTAMP:${stamp.toISOString().replace(/[-:]|\.\d+/g, '')}`, ...when,
      `SUMMARY:${esc(`[${name[item.kind]}] ${item.label}`)}`, `DESCRIPTION:${esc(`${result.title}\n달력에 넣기 전 원문과 맞는지 확인한 날짜만 믿으세요.`)}`,
      ...(item.kind === 'due' ? ['BEGIN:VALARM', 'ACTION:DISPLAY', `DESCRIPTION:${esc(item.label)}`, 'TRIGGER:-P1D', 'END:VALARM'] : []), 'END:VEVENT'];
  });
  return ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//ChaCha Labs//Deadline//KO', ...events, 'END:VCALENDAR'].map(fold).join('\r\n') + '\r\n';
}
