"""시작 코드에 --provider api를 더합니다. 시작 코드 폴더 안에서 한 번 실행합니다.

python3 ../extras/add_api_provider.py
"""
import shutil
from pathlib import Path

here, kit = Path(__file__).resolve().parent, Path.cwd()
if not (kit / "service" / "providers.py").exists():
    raise SystemExit("시작 코드 폴더(service 폴더가 있는 곳) 안에서 실행하세요.")
shutil.copy(here / "api_provider.py", kit / "service" / "api_provider.py")
edits = {
    "service/providers.py": [('    raise ValueError(f"모르는 provider: {name}")',
                              '    if name == "api":\n        from .api_provider import ApiProvider\n        return ApiProvider()\n    raise ValueError(f"모르는 provider: {name}")')],
    "service/server.py": [('choices=["mock", "claude", "codex"]', 'choices=["mock", "claude", "codex", "api"]')],
    "service/evaluate.py": [('choices=["mock", "claude", "codex"]', 'choices=["mock", "claude", "codex", "api"]')],
    "service/ask.py": [('choices=["mock", "claude", "codex"]', 'choices=["mock", "claude", "codex", "api"]')],
}
for name, pairs in edits.items():
    text = (kit / name).read_text(encoding="utf-8")
    for old, new in pairs:
        if new in text:
            continue
        if text.count(old) != 1:
            raise SystemExit(f"{name}에서 고칠 곳을 찾지 못했습니다. 이미 고친 파일인지 확인하세요.")
        text = text.replace(old, new)
    (kit / name).write_text(text, encoding="utf-8")
print("더했습니다. 예: python3 -m service.ask \"질문\" --provider api")
