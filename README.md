# 진준형 포트폴리오

AI 모델과 에이전트를 만드는 개발자입니다. 최근에 혼자 기획하고 만든 프로젝트 세 가지를 정리했습니다.

| 프로젝트 | 한 줄 소개 | 기간 | 상태 |
|---|---|---|---|
| [제조사 시스템 AIOps](aiops/README.md) | 모든 AI 요청을 통제하는 허브 위에서, 경보의 원인을 조사하는 에이전트 | 2026.12 | [시연 서버](https://plant.ai-agent-develop.cloud) 공개 |
| [AI 마작 점수 계산](mahjong/README.md) | 탁자 위 카메라 한 대로 점수 계산부터 대국 기록, AI 복기까지 | 2026.10 ~ 2026.12 | [매장 대국 영상](https://youtu.be/4LbvlWbvBe0) 공개 |
| [리서치 데스크](research-desk/README.md) | 조선업 공시를 온톨로지로 정리해, 애널리스트의 질문에 근거와 함께 답하는 에이전트 | 2026.12 ~ | 개발 중 |

## 프로젝트

### [제조사 시스템 AIOps](aiops/README.md)

[![경보 조사 화면: 침입 경로를 그림으로 보여 주고 같은 화면에서 조치한다](aiops/images/investigation.png)](aiops/README.md)

가상의 발전 기자재 제조사에 AI를 들인다고 가정하고, 사내 인프라와 AI 허브, 경보 조사 에이전트를 만들었습니다. AI는 허용된 자료만 보고, 시스템을 바꾸는 일은 담당자가 승인하거나 직접 눌러야 실행됩니다. 로그에 거짓 지시를 심어 에이전트를 속여 보며 약점을 찾아 고쳤습니다.

`Claude API` `llama.cpp` `PyTorch` `FastAPI` `React` `SQL Server` `Docker` `AWS` `Terraform`

### [AI 마작 점수 계산](mahjong/README.md)

[![점수 계산 결과 화면](mahjong/images/score-result.jpg)](mahjong/README.md)

누군가 이기면 탁자 사진을 읽어 점수를 계산하고, 대국 기록과 AI 복기까지 이어 주는 서비스입니다. 외부 LLM으로 하던 판독을 직접 학습한 모델 세 개로 바꿔 한 장면 판독 시간을 15.1초에서 5.8초로 줄였고(중앙값), 손님이 낀 실제 대국 한 게임을 점수 오류 없이 마쳤습니다.

`PyTorch` `YOLO` `ONNX Runtime` `LangGraph` `Flutter` `FastAPI` `React` `PostgreSQL` `AWS` `MLflow`

### [리서치 데스크](research-desk/README.md)

[![계약 화면: 계약 하나의 정정 이력과 매출 진행을 한 시간 축에 보여 준다](research-desk/images/contract-history.png)](research-desk/README.md)

같은 계약을 여러 회사가 공시하고 뒤에 금액이 바뀌기 때문에, 공시를 그대로 더하면 수주액이 틀립니다. 조선·조선기자재 29개 회사의 실제 공시를 계약 단위로 이어 온톨로지로 정리하고, 에이전트가 그 위에서 근거 공시와 함께 답하게 했습니다. 온톨로지의 효과는 판정 기준을 먼저 적어 두고 576번 실행해 쟀습니다.

`Claude` `LangGraph` `RDF/SPARQL` `SHACL` `PostgreSQL` `pgvector` `FastAPI` `React`

## 일하는 방식

- **AI가 틀려도 안전한 구조를 먼저 만듭니다.** 권한, 승인, 기록은 에이전트가 건너뛸 수 없는 곳에 둡니다.
- **답이 정해진 일은 코드와 작은 모델에 맡깁니다.** LLM은 추론이 필요한 일에만 씁니다.
- **합격 기준은 재기 전에 적습니다.** 효과가 없던 시도와 한계도 숫자와 함께 남깁니다.

세 프로젝트 모두 코드를 쓸 때 AI 코딩 도구(Claude Code)를 활용했습니다.

## 연락처

- Email: junhyeong7757@gmail.com
- GitHub: [@jjh7757](https://github.com/jjh7757)
