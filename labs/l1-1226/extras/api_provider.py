"""API 키로 모델을 부르는 provider. 무료 키와 유료 키 모두 같은 방식으로 씁니다.

OpenAI와 같은 모양(/chat/completions)을 받는 곳이면 주소만 바꿔서 쓸 수 있습니다.
쓰기 전에 환경 변수 세 개를 정합니다. 키는 파일에 적지 않습니다.

  LLM_BASE_URL  예: https://api.openai.com/v1
  LLM_API_KEY   각 서비스에서 받은 키
  LLM_MODEL     각 서비스의 모델 목록에 적힌 이름

이 provider를 쓰면 질문과 my_docs에서 찾은 조각이 그 서비스의 서버로 전송됩니다.
"""
import json
import os
import urllib.error
import urllib.request

from .providers import build_prompt, parse


class ApiProvider:
    name = "api"

    def __init__(self, timeout=60):
        missing = [k for k in ("LLM_BASE_URL", "LLM_API_KEY", "LLM_MODEL") if not os.environ.get(k)]
        if missing:
            raise RuntimeError("환경 변수가 없습니다: " + ", ".join(missing))
        self.url = os.environ["LLM_BASE_URL"].rstrip("/") + "/chat/completions"
        self.key, self.model, self.timeout = os.environ["LLM_API_KEY"], os.environ["LLM_MODEL"], timeout

    def next_action(self, state):
        body = {"model": self.model, "messages": [{"role": "user", "content": build_prompt(state)}]}
        request = urllib.request.Request(self.url, data=json.dumps(body).encode("utf-8"), method="POST",
                                         headers={"Content-Type": "application/json", "Authorization": f"Bearer {self.key}"})
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                data = json.loads(response.read())
        except urllib.error.HTTPError as error:  # 키가 틀리거나 한도를 넘으면 여기로 옵니다
            raise RuntimeError(f"API 오류 {error.code}: {error.read().decode('utf-8', 'ignore')[:200]}")
        return parse(data["choices"][0]["message"]["content"])
