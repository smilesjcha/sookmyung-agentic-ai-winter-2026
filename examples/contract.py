"""출력 계약 검사: 1) JSON 읽기 2) Schema 3) 업무 규칙.

python -m examples.contract examples/outputs/pass.json
python -m examples.contract examples/outputs/fail.json
python -m examples.contract examples/outputs/fail.json examples/outputs/pass.json   # 첫 시도와 다시 요청한 결과

check_schema는 이 예제의 Schema에 쓰인 키워드만 검사하는 교육용 구현입니다.
실제 프로젝트에서는 jsonschema, Pydantic 같은 검증 라이브러리를 사용합니다.
"""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMA = json.loads((HERE / "answer.schema.json").read_text(encoding="utf-8"))
DOCUMENTS = json.loads((HERE.parent / "starter/fixtures/documents.json").read_text(encoding="utf-8"))
KNOWN = {doc["id"] for doc in DOCUMENTS}
TYPES = {"object": dict, "array": list, "string": str, "boolean": bool}


def check_schema(value, schema, path="$"):
    """어긋난 곳의 목록을 돌려줍니다. 빈 목록이면 통과입니다."""
    if not isinstance(value, TYPES[schema["type"]]):
        return [f"{path}: {schema['type']} 형식이 아님"]
    errors = []
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: 허용되지 않은 값 '{value}'")
    if isinstance(value, str):
        if len(value) < schema.get("minLength", 0):
            errors.append(f"{path}: 너무 짧음")
        if len(value) > schema.get("maxLength", len(value)):
            errors.append(f"{path}: 너무 김")
    if isinstance(value, list):
        for index, item in enumerate(value):
            errors += check_schema(item, schema["items"], f"{path}[{index}]")
    if isinstance(value, dict):
        properties = schema["properties"]
        errors += [f"{path}.{name}: 필수 필드 없음" for name in schema["required"] if name not in value]
        if schema.get("additionalProperties") is False:
            errors += [f"{path}.{name}: 정의되지 않은 필드" for name in value if name not in properties]
        for name in properties:
            if name in value:
                errors += check_schema(value[name], properties[name], f"{path}.{name}")
    return errors


def check_rules(value):
    """Schema로 적기 어려운 업무 규칙입니다."""
    errors = [f"$.citations: 없는 문서 '{item}'" for item in value["citations"] if item not in KNOWN]
    if value["status"] == "answered" and not value["citations"]:
        errors.append("$.citations: 답변에 출처가 없음")
    return errors


def check(text):
    """(통과 여부, 멈춘 단계, 오류 목록)을 돌려줍니다."""
    try:
        value = json.loads(text)
    except json.JSONDecodeError as error:
        return False, "json", [f"JSON으로 읽을 수 없음 (줄 {error.lineno})"]
    errors = check_schema(value, SCHEMA)
    if errors:
        return False, "schema", errors
    errors = check_rules(value)
    return (False, "rules", errors) if errors else (True, "done", [])


def accept(generate, max_retries=1):
    """오류를 알려 주며 정해진 횟수만 다시 요청하고, 그래도 안 되면 사람에게 넘깁니다."""
    errors = []
    for attempt in range(1, max_retries + 2):
        text = generate(errors)
        passed, _, errors = check(text)
        if passed:
            return {"result": "accepted", "attempts": attempt, "value": json.loads(text)}
    return {"result": "handoff", "attempts": attempt, "errors": errors}


def show(text, title=""):
    passed, stage, errors = check(text)
    print(title + ("통과" if passed else f"거절 · {stage} 단계"))
    for error in errors:
        print(f"  - {error}")
    return passed


def main():
    parser = argparse.ArgumentParser(description="Check outputs against the answer contract")
    parser.add_argument("files", type=Path, nargs="+", help="하나면 검사만, 여러 개면 순서대로 시도한 출력으로 봅니다")
    texts = [path.read_text(encoding="utf-8") for path in parser.parse_args().files]
    if len(texts) == 1:
        raise SystemExit(0 if show(texts[0]) else 1)
    outputs = iter(enumerate(texts, 1))

    def generate(errors):
        number, text = next(outputs)
        show(text, f"{number}번째 시도: ")
        return text

    result = accept(generate, max_retries=len(texts) - 1)
    print("결과: 초안으로 채택" if result["result"] == "accepted" else "결과: 사람에게 넘김")
    raise SystemExit(0 if result["result"] == "accepted" else 1)


if __name__ == "__main__":
    main()
