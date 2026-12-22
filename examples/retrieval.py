"""같은 문서 5건을 세 가지 방식으로 찾아 순위를 비교합니다.

python -m examples.retrieval "장학금 서류"

word   : 낱말이 겹치는 정도(BM25)
meaning: 손으로 만든 뜻 사전으로 벡터를 만들어 비교. 학습한 임베딩 모델이 아닙니다.
hybrid : 두 순위를 RRF로 합침
"""
import argparse
import json
import math
from pathlib import Path

DOCS = json.loads((Path(__file__).resolve().parent.parent / "starter/fixtures/documents.json").read_text(encoding="utf-8"))
# 같은 축에 놓인 말은 같은 뜻으로 봅니다. 실제 임베딩 모델은 이 관계를 데이터에서 배웁니다.
MEANING = {
    "책": ("도서관", "책", "열람", "빌리"),
    "돈": ("장학금", "등록금", "지원금"),
    "서류": ("서류", "성적표", "신청서", "준비물"),
    "밥": ("식당", "식사", "밥", "점심"),
    "과제": ("프로젝트", "README", "데모", "과제", "숙제"),
    "자리": ("실습실", "예약", "자리", "빈방"),
    "시각": ("시간", "오전", "오후", "언제", "몇 시"),
}


def full_text(doc):
    return doc["title"] + " " + doc["text"]


def words(query):
    return [w.strip("?!.,") for w in query.split() if len(w.strip("?!.,")) >= 2]


def word_scores(query, k1=1.5, b=0.75):
    """BM25: 드문 낱말에 큰 점수를 주고, 긴 문서의 점수는 낮춥니다."""
    texts = {d["id"]: full_text(d) for d in DOCS}
    average = sum(map(len, texts.values())) / len(texts)
    scores = dict.fromkeys(texts, 0.0)
    for w in words(query):
        df = sum(w in t for t in texts.values())
        idf = math.log(1 + (len(texts) - df + 0.5) / (df + 0.5))
        for key, t in texts.items():
            tf = t.count(w)
            scores[key] += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * len(t) / average))
    return scores


def vector(text):
    return [sum(w in text for w in group) for group in MEANING.values()]


def meaning_scores(query):
    """두 벡터의 코사인 유사도. 방향이 같을수록 1에 가깝습니다."""
    q = vector(query)
    size = lambda v: math.sqrt(sum(x * x for x in v))
    return {d["id"]: (sum(x * y for x, y in zip(q, v)) / (size(q) * size(v)) if any(q) and any(v) else 0.0)
            for d in DOCS for v in [vector(full_text(d))]}


def rank(scores):
    return [(k, s) for k, s in sorted(scores.items(), key=lambda p: -p[1]) if s > 0]


def rrf(*rankings, k=60):
    """Reciprocal Rank Fusion: 점수는 버리고 순위만 써서 1/(k+순위)를 더합니다."""
    total = {}
    for ranking in rankings:
        for place, (key, _) in enumerate(ranking, 1):
            total[key] = total.get(key, 0.0) + 1 / (k + place)
    return rank(total)


def search(query, method="hybrid", top=2):
    by_word, by_meaning = rank(word_scores(query)), rank(meaning_scores(query))
    return {"word": by_word, "meaning": by_meaning, "hybrid": rrf(by_word, by_meaning)}[method][:top]


def main():
    parser = argparse.ArgumentParser(description="Compare three teaching retrievers on five synthetic documents")
    parser.add_argument("query", nargs="+")
    for query in parser.parse_args().query:
        print(f"질문: {query}")
        for name in ("word", "meaning", "hybrid"):
            found = search(query, name)
            digits = 4 if name == "hybrid" else 2
            print(f"  {name:<8}", "   ".join(f"{i}. {key} {score:.{digits}f}" for i, (key, score) in enumerate(found, 1)) or "없음")


if __name__ == "__main__":
    main()
