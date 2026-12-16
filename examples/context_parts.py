"""문맥의 네 요소를 하나씩 빼면서 출력 차이를 봅니다.

python -m examples.context_parts                       # 네 요소 모두
python -m examples.context_parts --without retrieved   # 검색 문서를 뺀 경우
python -m examples.context_parts --compare             # 다섯 경우를 한 표로

mock_model은 규칙으로 만든 모형입니다. 어느 요소가 출력의 어느 부분을 맡는지
보여 주기 위한 것이며, 실제 LLM의 답이나 품질이 아닙니다.
"""
import argparse

from starter.harness import search_documents

QUESTION = "장학금 신청에 필요한 서류가 뭔가요?"


def build_context(question=QUESTION, without=()):
    """모델에 넣을 문맥을 이름표가 붙은 조각으로 만듭니다."""
    document = search_documents(question)[0]
    parts = {
        "instruction": "제공된 문서만 근거로 답한다. 문서에 없으면 모른다고 답한다.",
        "examples": "질문: 식당 시간은? → 답변: 11시부터 2시까지 / 출처: meal",
        "retrieved": f"[{document['id']}] {document['text']}",
        "memory": "이 학생은 지난 대화에서 신청서를 이미 작성했다고 말했다.",
    }
    return {name: text for name, text in parts.items() if name not in without}


def mock_model(context):
    """요소가 있고 없음에 따라 정해진 문장을 고릅니다."""
    if "retrieved" in context:
        answer, source = "성적표와 신청서가 필요합니다.", "scholarship"
        if "memory" in context:
            answer = "신청서는 작성하셨으니 성적표만 준비하면 됩니다."
    elif "instruction" in context:
        answer, source = "제공된 문서에서 확인하지 못했습니다.", "없음"
    else:
        answer, source = "보통 추천서와 통장 사본을 냅니다.", "없음"
    return f"답변: {answer} / 출처: {source}" if "examples" in context else answer


def compare():
    names = list(build_context())
    rows = []
    for removed in [None] + names:
        context = build_context(without=(removed,))
        rows.append((removed or "(전체)", sum(map(len, context.values())), mock_model(context)))
    return rows


def main():
    parser = argparse.ArgumentParser(description="Toggle the four context parts (Mock)")
    parser.add_argument("--without", nargs="*", default=[], choices=list(build_context()))
    parser.add_argument("--compare", action="store_true")
    args = parser.parse_args()
    if args.compare:
        for removed, size, output in compare():
            print(f"{removed:<12}{size:>4}자  {output}")
        return
    context = build_context(without=args.without)
    for name, text in context.items():
        print(f"{name:<12}{len(text):>3}자  {text}")
    print("\n" + mock_model(context))


if __name__ == "__main__":
    main()
