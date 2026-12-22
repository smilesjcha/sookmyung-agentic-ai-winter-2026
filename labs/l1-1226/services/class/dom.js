// 사용자가 넣은 글은 모두 글자로만 그립니다.
export const $ = (id) => document.getElementById(id);
export function el(tag, props = {}, ...children) {
  const node = document.createElement(tag);
  for (const [key, value] of Object.entries(props)) {
    if (key.startsWith('on')) node.addEventListener(key.slice(2), value);
    else if (key === 'class') node.className = value;
    else if (value !== false && value != null) node.setAttribute(key, value === true ? '' : value);
  }
  node.append(...children.flat().filter((c) => c != null && c !== false));
  return node;
}
export function download(name, text, type) {
  const url = URL.createObjectURL(new Blob([text], { type }));
  el('a', { href: url, download: name }).click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
// 원문을 줄마다 그리고, 고른 줄을 표시한 뒤 그 줄로 옮깁니다.
export function paintSheet(sheet, lines) { sheet.replaceChildren(...lines.map((line) => el('p', {}, line || ' '))); }
export function pointAt(sheet, index) {
  [...sheet.children].forEach((p, i) => p.classList.toggle('on', i === index));
  const line = sheet.children[index];
  if (line) sheet.scrollTo({ top: line.offsetTop - sheet.offsetTop - sheet.clientHeight / 3, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
}
