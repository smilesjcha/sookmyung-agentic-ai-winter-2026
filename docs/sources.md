# 참고 자료

기술 자료 확인일: 2026-10-21. 날짜·교과 구성은 학교 담당 교수자가 제공한 운영 조건을 반영한 제안이다. 원 이메일과 행정 자료는 이 저장소에 포함하지 않는다.

| 주제 | 공식 자료 |
|---|---|
| Codex 프로젝트 지침 | https://developers.openai.com/codex/guides/agents-md |
| Codex CLI 설치·실행 | https://developers.openai.com/codex/cli |
| Claude Code 메모리 | https://code.claude.com/docs/en/memory |
| Claude Code 시작 | https://code.claude.com/docs/en/quickstart |
| 장기 실행 하네스 | https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents |
| Agent 평가 | https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents |
| MCP | https://modelcontextprotocol.io/docs/getting-started/intro |
| A2A | https://a2a-protocol.org/latest/ |
| MLX-LM | https://github.com/ml-explore/mlx-lm |
| PEFT | https://huggingface.co/docs/peft/index |
| TRL | https://huggingface.co/docs/trl/index |

## V01 장 1에서 인용한 문헌

확인일: 2026-12-14. 수치는 각 문헌의 초록 또는 본문 기준이다.

| 문헌 | 인용한 내용 | 링크 |
|---|---|---|
| Sculley 외, Hidden Technical Debt in Machine Learning Systems, NIPS 2015 | 그림 1: 실제 시스템에서 모델 코드는 작은 부분 | https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html |
| Noy·Zhang, Experimental evidence on the productivity effects of generative artificial intelligence, Science 381(6654), 2023 | 전문직 453명, 작업 시간 40% 감소, 품질 18% 상승 | https://doi.org/10.1126/science.adh2586 |
| Brynjolfsson·Li·Raymond, Generative AI at Work, NBER Working Paper 31161, 2023 | 상담원 5,179명, 평균 14%, 신입·저숙련 34%. 학술지판(QJE 140(2), 2025)은 5,172명, 15% | https://doi.org/10.1093/qje/qjae044 |
| Peng 외, The Impact of AI on Developer Productivity: Evidence from GitHub Copilot, 2023 | 과제를 55.8% 더 빨리 완료 | https://arxiv.org/abs/2302.06590 |
| Becker 외(METR), Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity, 2025 | 숙련 개발자 16명, 과제 246건, 작업 시간 19% 증가 | https://arxiv.org/abs/2507.09089 |
| Dell'Acqua 외, Navigating the Jagged Technological Frontier, HBS Working Paper 24-013, 2023 | 컨설턴트 758명. 경계 안 12.2%·25.1%·40% 이상, 경계 밖 19%p | https://ssrn.com/abstract=4573321 |
| Christensen 외, Know Your Customers' "Jobs to Be Done", Harvard Business Review, 2016년 9월 | 해결할 일 관점 | https://hbr.org/2016/09/know-your-customers-jobs-to-be-done |
| Ries, Minimum Viable Product: a guide, 2009 | MVP의 정의 | https://www.startuplessonslearned.com/2009/08/minimum-viable-product-guide.html |
| Paleyes·Urma·Lawrence, Challenges in Deploying Machine Learning: A Survey of Case Studies, ACM Computing Surveys 55(6), 2022 | 배포 단계별 어려움 | https://doi.org/10.1145/3533378 |
| Shankar 외, Who Validates the Validators?, UIST 2024 | 평가 기준은 결과를 보며 바뀐다 | https://arxiv.org/abs/2404.12272 |

모델명·CLI 세부 옵션·프로토콜 버전은 수업 전 공식 문서와 설치 버전을 다시 확인한다. 예제의 데이터·응답은 합성이며 특정 기업의 실제 프로젝트를 재현하지 않는다.

## V01 장 2에서 인용한 문헌

확인일: 2026-12-15. 수치는 각 문헌의 초록 또는 본문 기준이다.

| 문헌 | 인용한 내용 | 링크 |
|---|---|---|
| Russell·Norvig, Artificial Intelligence: A Modern Approach, 4판, 2장 Intelligent Agents | Agent의 정의: 환경을 지각하고 환경에 행동하는 것 | https://aima.cs.berkeley.edu/4th-ed/pdfs/newchap02.pdf |
| Anthropic, Building effective agents, 2024-12-19 | Workflow와 Agent의 구분, Workflow의 다섯 가지 틀, 가장 단순한 해법에서 시작한다는 원칙 | https://www.anthropic.com/engineering/building-effective-agents |
| Yao 외, ReAct: Synergizing Reasoning and Acting in Language Models, ICLR 2023 | 추론과 행동을 번갈아 생성하는 방식 | https://arxiv.org/abs/2210.03629 |
| Feng·McDonald·Zhang, Levels of Autonomy for AI Agents, 2025 | 사용자의 역할로 나눈 다섯 단계: 운영자, 협력자, 자문역, 승인자, 관찰자 | https://arxiv.org/abs/2506.12469 |
| Parasuraman·Sheridan·Wickens, A model for types and levels of human interaction with automation, IEEE Trans. SMC-A 30(3), 2000 | 자동화의 네 종류(정보 수집, 정보 분석, 결정, 실행)와 수준 | https://doi.org/10.1109/3468.844354 |
| Yao·Shinn·Razavi·Narasimhan, τ-bench, 2024 | 당시 최고 수준 Agent의 과제 성공률 50% 미만, 소매 영역 pass^8 25% 미만 | https://arxiv.org/abs/2406.12045 |
| Kwa 외(METR), Measuring AI Ability to Complete Long Software Tasks, 2025 | 50% 과제 완료 시간 지평, 약 7개월마다 두 배, 발표 당시 약 50분 | https://arxiv.org/abs/2503.14499 |
| Kapoor 외, AI Agents That Matter, 2024 | 비용을 통제한 평가, 단순한 기준선이 HumanEval에서 복잡한 구조를 더 낮은 비용으로 앞섬 | https://arxiv.org/abs/2407.01502 |

장표의 성공률 곱셈(95%를 5·10·20번 곱한 값)과 과제 길이 곡선은 설명용 계산과 개념도이며, 문헌의 측정값이 아니다.

## V01 장 3에서 인용한 문헌

확인일: 2026-12-15.

| 문헌 | 인용한 내용 | 링크 |
|---|---|---|
| Boehm·Basili, Software Defect Reduction Top 10 List, IEEE Computer 34(1), 2001 | 출시 뒤의 수정은 요구사항·설계 단계보다 100배 비싼 경우가 많고, 작고 덜 중요한 시스템에서는 5배 정도 | https://doi.org/10.1109/2.962984 |
| Ubl, Design Docs at Google, Industrial Empathy, 2020 | 설계 문서의 목적, 문서가 필요 없는 경우 | https://www.industrialempathy.com/posts/design-docs-at-google/ |
| Bezos, 2017 Letter to Shareholders, Amazon, 2018-04 | 글로 쓰는 회의 문서와 걸리는 시간 | https://www.aboutamazon.com/news/company-news/2017-letter-to-shareholders |
| Working Backwards, The PR/FAQ process | 완성된 날의 보도자료부터 쓰는 방법 | https://workingbackwards.com/resources/working-backwards-pr-faq/ |
| Wake, INVEST in Good Stories, and SMART Tasks, 2003 | 좋은 요구사항의 조건 | https://xp123.com/invest-in-good-stories-and-smart-tasks/ |
| Brown, The C4 model for visualising software architecture | 설계 그림의 네 단계 | https://c4model.com/ |
| Nygard, Documenting Architecture Decisions, Cognitect, 2011 | ADR의 형식, 뒤집힌 결정도 남기기 | https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions |
| Grace·Hadfield·Olivares·De Jonghe, Demystifying evals for AI agents, Anthropic, 2026-01-09 | 평가 과제의 구성, 해야 할 때와 하지 말아야 할 때를 함께 시험 | https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents |

## V01 장 4에서 인용한 문헌

확인일: 2026-12-15. 수치는 각 문헌의 본문 기준이다.

| 문헌 | 인용한 내용 | 링크 |
|---|---|---|
| Buehler·Griffin·Ross, Exploring the "Planning Fallacy", Journal of Personality and Social Psychology 67(3), 1994 | 졸업 논문 완료 예상 33.9일, 실제 55.5일, 예상 기간 안에 끝낸 비율 29.7%. 지난 경험을 예측과 연결하면 낙관 편향이 사라짐 | https://doi.org/10.1037/0022-3514.67.3.366 |
| Sambasivan 외, "Everyone wants to do the model work, not the data work": Data Cascades in High-Stakes AI, CHI 2021 | 실무자 53명 면담, 92%가 데이터 연쇄를 한 번 이상 경험 | https://doi.org/10.1145/3411764.3445518 |
| Google PAIR, People + AI Guidebook, User Needs + Defining Success | AI가 어울리는 일과 없는 편이 나은 일 | https://pair.withgoogle.com/guidebook/ |
| Zinkevich, Rules of Machine Learning, Google | 규칙 1: 머신러닝 없이 출시하는 것을 두려워하지 말 것 | https://developers.google.com/machine-learning/guides/rules-of-ml |
| NIST AI 600-1, Generative Artificial Intelligence Profile, 2024 | 생성형 AI의 위험 12개 가운데 4개를 골라 풀어 씀 | https://doi.org/10.6028/NIST.AI.600-1 |
| OWASP, Top 10 for LLM Applications 2025, LLM06: Excessive Agency | 지나친 기능·권한·자율성과 완화 방법 | https://genai.owasp.org/llmrisk/llm062025-excessive-agency/ |
| McBride, RICE: Simple prioritization for product managers, Intercom, 2018 | 우선순위 점수와 사용할 때의 주의 | https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/ |

장 4의 3주 시간 예산, 후보 점수표, PM 사례의 수치는 설명용 가정이며 문헌의 측정값이 아니다.

## V02 장 1에서 인용한 문헌

확인일: 2026-12-16. 수치는 각 문헌의 초록 또는 본문 기준이다.

| 문헌 | 인용한 내용 | 링크 |
|---|---|---|
| Anthropic, Effective context engineering for AI agents, 2025-09-29 | 문맥을 한정된 자원으로 보고 꼭 필요한 정보를 고르는 관점 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| Min 외, Rethinking the Role of Demonstrations, EMNLP 2022 | 모델 12개에서 예시의 정답을 무작위로 바꿔도 성능이 조금만 떨어짐 | https://arxiv.org/abs/2202.12837 |
| Lu 외, Fantastically Ordered Prompts and Where to Find Them, ACL 2022 | 예시의 순서에 따라 성능이 달라짐 | https://arxiv.org/abs/2104.08786 |
| Liu 외, Lost in the Middle, TACL 2024 | 긴 문맥의 가운데에 둔 정보를 놓치기 쉬움 | https://arxiv.org/abs/2307.03172 |
| Hong·Troynikov·Huber, Context Rot, Chroma, 2025-07-14 | 모델 18개에서 입력이 길어질수록 성능이 고르지 않게 떨어짐 | https://research.trychroma.com/context-rot |
| Shi 외, Large Language Models Can Be Easily Distracted by Irrelevant Context, ICML 2023 | 관계없는 정보가 들어가면 정답률이 떨어짐 | https://arxiv.org/abs/2302.00093 |

## V02 장 2에서 인용한 문헌

확인일: 2026-12-16.

| 문헌 | 인용한 내용 | 링크 |
|---|---|---|
| JSON Schema, Understanding JSON Schema: object | 필수 속성과 추가 속성의 기본 동작 | https://json-schema.org/understanding-json-schema/reference/object |
| OpenAI, Introducing Structured Outputs in the API, 2024-08-06 | 자체 평가에서 40% 미만, 93%, 100%. 거절과 길이 한도의 예외 | https://openai.com/index/introducing-structured-outputs-in-the-api/ |
| Anthropic, Structured outputs, Claude Platform Docs | 거절·끊김의 예외, 글자 수와 숫자 범위 제약 미지원 | https://platform.claude.com/docs/en/build-with-claude/structured-outputs |
| Willard·Louf, Efficient Guided Generation for Large Language Models, 2023 | 형식에 맞는 토큰만 고르게 하는 원리 | https://arxiv.org/abs/2307.09702 |
| Tam 외, Let Me Speak Freely?, 2024 | 형식 제한이 추론 과제의 성능을 낮추고 분류 과제에는 도움이 되기도 함 | https://arxiv.org/abs/2408.02442 |
| King, Parse, don't validate, 2019-11-05 | 검사를 경계에 모으기 | https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/ |

## V02 장 3에서 인용한 문헌

확인일: 2026-12-16.

| 문헌 | 인용한 내용 | 링크 |
|---|---|---|
| Liang 외, Prompts Are Programs Too!, 2024 | 개발자 20명 면담. 8명이 수정 뒤 성능이 나빠진 경험을 언급, 이전 버전을 찾기 어려움 | https://arxiv.org/abs/2409.12447 |
| Sclar 외, Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design, ICLR 2024 | 모양만 다른 프롬프트 사이의 정확도 차이 최대 76점(LLaMA-2-13B) | https://arxiv.org/abs/2310.11324 |
| Chen·Zaharia·Zou, How Is ChatGPT's Behavior Changing over Time?, 2023 | GPT-4의 소수 판별 84%(2023년 3월), 51%(6월) | https://arxiv.org/abs/2307.09009 |

시연의 통과·실패 수는 규칙으로 답하는 모형(`RuleProvider`)의 출력이며 실제 모델의 성능이 아니다.

## V02 장 4에서 인용한 문헌

확인일: 2026-12-16.

| 문헌 | 인용한 내용 | 링크 |
|---|---|---|
| SmartBear·Cisco, Best Kept Secrets of Peer Code Review, 2006 | 검토 2,500건. 한 번에 200줄 미만, 최대 400줄, 60분 안쪽 | https://static0.smartbear.co/support/media/resources/cc/book/code-review-cisco-case-study.pdf |
| Google Engineering Practices, Small CLs | 100줄은 대체로 적당, 1,000줄은 대개 너무 큼 | https://google.github.io/eng-practices/review/developer/small-cls.html |
| Sadowski 외, Modern Code Review: A Case Study at Google, ICSE-SEIP 2018 | 바뀐 줄의 중앙값 24줄 | https://doi.org/10.1145/3183519.3183525 |
| Perry 외, Do Users Write More Insecure Code with AI Assistants?, CCS 2023 | AI 도우미를 쓴 참가자의 코드가 덜 안전했지만 더 안전하다고 믿는 경향 | https://arxiv.org/abs/2211.03622 |
| Gloaguen 외, Evaluating AGENTS.md, 2026 | 지침 파일이 성공률을 대체로 높이지 못하고 비용은 20% 넘게 늘림 | https://arxiv.org/abs/2602.11988 |
| agents.md | AGENTS.md 형식 | https://agents.md/ |
| Claude Code Docs, Memory / Best practices | 파일 하나에 200줄 미만 권장, 확인 방법을 함께 주기 | https://code.claude.com/docs/en/memory , https://code.claude.com/docs/en/best-practices |
| Codex, Custom instructions with AGENTS.md | 작업 전에 AGENTS.md를 읽음 | https://developers.openai.com/codex/guides/agents-md |

PM 사례의 사건, 줄 수, 시간은 설명용으로 만든 가상의 이야기다.

## V03 장 1에서 인용한 문헌

확인일: 2026-12-17. 수치는 각 문헌의 본문 기준이다.

| 문헌 | 인용한 내용 | 링크 |
|---|---|---|
| Lewis 외, Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, NeurIPS 2020 | 검색과 생성을 묶은 RAG의 처음 제안 | https://arxiv.org/abs/2005.11401 |
| Karpukhin 외, Dense Passage Retrieval for Open-Domain Question Answering, EMNLP 2020 | 질문과 문서를 벡터로 바꾸어 찾는 방법과 BM25의 비교 | https://arxiv.org/abs/2004.04906 |
| Thakur 외, BEIR, NeurIPS 2021 Datasets and Benchmarks | 처음 보는 분야에서 BM25 대비 평균 차이(−47.7%, −2.8%, +11%) | https://arxiv.org/abs/2104.08663 |
| Cormack·Clarke·Büttcher, Reciprocal Rank Fusion, SIGIR 2009 | 순위의 역수를 더해 여러 검색 결과를 합치는 방법 | https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf |
| Anthropic, Introducing Contextual Retrieval, 2024-09 | 작은 자료는 통째로 넣기, 조각에 맥락을 붙이고 방법을 합칠 때의 실패율 감소 | https://www.anthropic.com/news/contextual-retrieval |
| Liu·Zhang·Liang, Evaluating Verifiability in Generative Search Engines, Findings of EMNLP 2023 | 생성형 검색의 문장과 출처가 맞는 비율 | https://arxiv.org/abs/2304.09848 |
| Wallat 외, Correctness is not Faithfulness in RAG Attributions, 2024 | 맞는 출처와 실제로 근거가 된 출처의 구분 | https://arxiv.org/abs/2412.18004 |

## V03 장 2에서 인용한 문헌

확인일: 2026-12-17. 법 조문은 2026년 9월 11일 시행본 기준이며 법률 자문이 아니다.

| 문헌 | 인용한 내용 | 링크 |
|---|---|---|
| Sumers·Yao·Narasimhan·Griffiths, Cognitive Architectures for Language Agents, TMLR 2024 | 에이전트 기억의 구분 | https://arxiv.org/abs/2309.02427 |
| Packer 외, MemGPT: Towards LLMs as Operating Systems, 2023 | 한정된 문맥과 바깥 저장소를 나누어 쓰는 구조 | https://arxiv.org/abs/2310.08560 |
| LangChain Docs, Memory overview | 단기 기억과 장기 기억의 구분 | https://docs.langchain.com/oss/python/concepts/memory |
| Wu 외, LongMemEval, ICLR 2025 | 긴 대화 기록을 통째로 읽힐 때의 정확도 하락 | https://arxiv.org/abs/2410.10813 |
| Dong 외, Memory Injection Attacks on LLM Agents via Query-Only Interaction, 2025 | 질문만으로 기억에 잘못된 내용을 심는 공격 | https://arxiv.org/abs/2503.03704 |
| 개인정보 보호법 제3조, 제21조, 제36조 | 최소한의 수집, 파기, 정정·삭제 요구 | https://www.law.go.kr/법령/개인정보보호법 |

## V03 장 3에서 인용한 문헌

확인일: 2026-12-17.

| 문헌 | 인용한 내용 | 링크 |
|---|---|---|
| Yao 외, ReAct: Synergizing Reasoning and Acting in Language Models, ICLR 2023 | 생각과 행동을 번갈아 하는 구조 | https://arxiv.org/abs/2210.03629 |
| Anthropic, Writing effective tools for agents, 2025 | 적고 신중하게 고른 도구, 이름과 설명, 결과의 길이 | https://www.anthropic.com/engineering/writing-tools-for-agents |
| AWS Builders' Library, Timeouts, retries, and backoff with jitter | 시간 한도, 재시도의 원칙, 다섯 층이 세 번씩 재시도할 때 243배, 멱등성 | https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/ |
| Simon Willison, The lethal trifecta for AI agents, 2025-06-16 | 비공개 자료, 믿을 수 없는 내용, 바깥 전송이 겹칠 때의 위험 | https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/ |

## V03 장 4에서 인용한 문헌

확인일: 2026-12-18. MCP 규격은 2026-07-28판 기준이다.

| 문헌 | 인용한 내용 | 링크 |
|---|---|---|
| Model Context Protocol, Architecture overview / Understanding MCP servers / Versioning | 호스트·클라이언트·서버, 도구·자료·지시문, 날짜로 된 버전 | https://modelcontextprotocol.io/docs/learn/architecture |
| Model Context Protocol 규격 2026-07-28, Tools / Transports | 메시지의 모양, stdio와 Streamable HTTP, 도구 표시를 믿지 않기 | https://modelcontextprotocol.io/specification/2026-07-28 |
| Model Context Protocol, Security Best Practices | 남이 만든 서버를 연결할 때의 위험 | https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices |
| Anthropic, Introducing the Model Context Protocol, 2024-11-25 | 처음 공개한 날짜와 목적 | https://www.anthropic.com/news/model-context-protocol |
| Anthropic, Introducing advanced tool use on the Claude Developer Platform, 2025-11-24 | 서버 5개·도구 58개의 설명이 약 5만 5천 토큰, 필요할 때 찾게 하면 85% 감소(자체 측정) | https://www.anthropic.com/engineering/advanced-tool-use |
| Gan·Sun, RAG-MCP, 2025 | 웹 검색 과제에서 정확도 13.62%, 43.13%. 방법마다 20회 시도한 작은 실험 | https://arxiv.org/abs/2505.03275 |

V03의 PM 사례에 나오는 학과, 수치, 사건은 설명용으로 만든 가상의 이야기다. 시연의 값은 모의 응답과 합성 문서로 잰 것이며 모델 품질의 증거가 아니다.
