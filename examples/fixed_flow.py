"""고정 흐름(Workflow): 검색 → 답변 구성. 다음 단계를 코드가 정합니다.

python -m examples.fixed_flow --query "도서관 운영 시간"
"""
import argparse
import json

from starter.harness import search_documents


def answer(query):
    documents = search_documents(query)                      # 1단계: 항상 검색
    text = documents[0]["text"] if documents else "합성 문서에서 관련 정보를 찾지 못했습니다."
    return {"flow": "fixed", "steps": ["search", "compose"],   # 2단계: 항상 답변 구성
            "answer": text, "citations": [doc["id"] for doc in documents]}


def main():
    parser = argparse.ArgumentParser(description="Fixed two-step flow over synthetic documents")
    parser.add_argument("--query", default="도서관 운영 시간")
    print(json.dumps(answer(parser.parse_args().query), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
