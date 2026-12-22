"""my_docs/의 글을 조각으로 나누고 찾습니다. (V03 장 1: 검색에서 출처 표기까지)"""
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "my_docs"


def load(folder=DOCS):
    """'## 소제목'마다 한 조각. id는 '파일이름#순서'입니다."""
    pieces = []
    for path in sorted(Path(folder).glob("*.md")) + sorted(Path(folder).glob("*.txt")):
        text = path.read_text(encoding="utf-8-sig")
        heading = re.match(r"#\s+(.+)", text)
        title = heading.group(1).strip() if heading else path.stem
        body = text[heading.end():] if heading else text
        for number, part in enumerate(p for p in re.split(r"(?m)^##\s+", body) if p.strip()):
            pieces.append({"id": f"{path.stem}#{number + 1}", "title": title, "text": part.strip()})
    return pieces


# 묻는 말은 문서에 잘 나오지 않으므로 빼고 찾습니다
ASKING = set("뭐예 예요 뭔가 가요 나요 어요 아요 에요 해요 돼요 되나 있어 있나 있을 알려 려줘 주세 세요 얼마 마나 언제 어디 디서 어떻 떻게 무엇".split())


def grams(text):
    """띄어쓰기에 덜 흔들리도록 조사를 떼고 두 글자씩 자릅니다. '장학금은' → 장학, 학금"""
    found = set()
    for word in re.findall(r"[가-힣]+|[a-z0-9]+", text.lower()):
        word = re.sub(r"(?<=[가-힣]{2})(은|는|이|가|을|를|에|의|로|도)$", "", word)
        if re.match(r"[a-z0-9]", word) or len(word) == 1:
            found.add(word)
        else:
            found.update(word[i:i + 2] for i in range(len(word) - 1))
    return found - ASKING


def search(query, limit=3, pieces=None, minimum=0.3):
    """질문의 두 글자 조각이 얼마나 들어 있는지로 점수를 매깁니다. 드문 조각일수록 무겁습니다.

    minimum: 이 점수보다 낮으면 '찾지 못함'으로 봅니다. 올리면 엄격해지고, 내리면 헐거워집니다.
    """
    pieces = load() if pieces is None else pieces
    wanted = grams(query)
    if not wanted or not pieces:
        return []
    bags = [grams(piece["title"] + " " + piece["text"]) for piece in pieces]
    weight = {g: math.log(1 + len(bags) / (1 + sum(g in bag for bag in bags))) for g in wanted}
    total = sum(weight.values())
    scored = [(sum(weight[g] for g in wanted if g in bag) / total, piece) for bag, piece in zip(bags, pieces)]
    scored = sorted((pair for pair in scored if pair[0] >= minimum), key=lambda pair: -pair[0])
    return [{**piece, "score": round(score, 3)} for score, piece in scored[:limit]]
