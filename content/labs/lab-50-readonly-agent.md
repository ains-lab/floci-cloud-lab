---
title: "실습 50 · 읽기 전용 에이전트: 재고와 영업시간 중 어느 도구를 부를까?"
description: "사용자는 자연어로 묻습니다. 모델이 바로 수량을 지어내지 않고 두 조회 도구 중 하나를 고릅니다. 애플리케이션이 도구를 실행하고, 결과를 모델에 돌려준 뒤 종료합니다."
weight: 50
url: /lab-50-readonly-agent.html
---

사용자는 자연어로 묻습니다. 모델이 바로 수량을 지어내지 않고 두 조회 도구 중 하나를 고릅니다. 애플리케이션이 도구를 실행하고, 결과를 모델에 돌려준 뒤 종료합니다.

## 설계 선택과 호출 흐름 {#flow}

**흐름:** 고객의 질문 → 로컬 모델의 행동 선택 → 앱의 허용 목록 → 매장 데이터 조회 → 관측값을 넣은 다음 모델 호출 → 답 또는 중단.

1. 같은 모델, 같은 도구 목록에 재고 질문과 폐점 시각 질문을 각각 넣습니다. 경로를 질문별 `if`문으로 정하지 않습니다.
2. 첫 선택이 `stock` 또는 `hours`이면 앱이 해당 매장 레코드만 읽습니다. 모델에 DB 자격이나 임의 쿼리 실행 권한을 주지 않습니다. 도구 결과를 다음 프롬프트에 넣습니다. 가능한 출력은 매번 같습니다. 도구명을 고르면 계속 조회하고 숫자를 고르면 답합니다.
3. 관측값을 받은 모델이 숫자를 답하면 앱은 루프를 끝냅니다. 단계 한도를 1로 낮춘 대조에서는 조회가 성공해도 최종 답을 내놓지 않아야 합니다. [고정 워크플로와 에이전트의 차이](https://www.anthropic.com/engineering/building-effective-agents)

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html)

## 모델 준비 {#model}

실행 환경은 Ubuntu x86-64 CPU입니다. Floci는 저장소만 담당합니다. 생성은 [Qwen2.5-0.5B-Instruct Q4_K_M](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF)을 [llama.cpp b8400](https://github.com/ggml-org/llama.cpp/releases/tag/b8400)으로 직접 실행합니다. 실제 AWS·유료 모델 API나 계정 키가 필요 없습니다. 별도의 빈 폴더에서 한 번만 다운로드하고 두 체크섬을 확인하세요. 다음 명령은 **터미널 C**에서 실행하며, 해당 터미널은 실습 중 열어 둡니다. 모델 서버에는 합성 입력만 넣습니다.

```bash
curl --fail --location --output llama.tar.gz 'https://github.com/ggml-org/llama.cpp/releases/download/b8400/llama-b8400-bin-ubuntu-x64.tar.gz' && \
  printf '%s  %s\n' e480a543bcbefb4ba8ad2e9fc732061a8b1ab4378e340b533d82f91f4209dd21 llama.tar.gz | sha256sum -c - && tar -xzf llama.tar.gz
curl --fail --location --output model.gguf 'https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/resolve/9217f5db79a29953eb74d5343926648285ec7e67/qwen2.5-0.5b-instruct-q4_k_m.gguf' && \
  printf '%s  %s\n' 74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db model.gguf | sha256sum -c - && \
  ./llama-b8400/llama-server -m model.gguf -a local-ai-lab --host 127.0.0.1 --port 18764 -c 2048 -t 2 -np 1 -ngl 0 --no-webui
```

터미널 B에는 [모델 호출 공통 파일](labs/series/ai_local.py)도 저장하세요. 실습 후 터미널 C에서 `Ctrl+C`로 종료합니다. 다운로드한 모델과 실행 파일은 자동으로 삭제되지 않습니다.

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/50-readonly-agent.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 50-readonly-agent.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/50-readonly-agent.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

{{< lab-script "series/ai_local.py" "로컬 모델 호출 전체 코드" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/50-readonly-agent.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 12:58:59 KST] GET /_floci/health
observed: model output = "stock"
observed: tool returned There are 73 items in stock.
observed: model output = "73"
observed: route ['stock', 'answer'] final 73
observed: model output = "hours"
observed: tool returned The shop closes at 19.
observed: model output = "19"
observed: route ['hours', 'answer'] final 19
observed: model output = "stock"
observed: tool returned There are 73 items in stock.
RESULT: stock -> numeric answer 73; hours -> numeric answer 19
PASS: budget=1 returned no final answer after one inventory lookup
observed: ResourceNotFoundException
CLEAN: store tool data table absent
```

## 결과 읽기와 정리 {#cleanup}

두 도구명과 종료 동작만 허용하는 제한된 단일 에이전트입니다. 여기서의 시간은 24시간제 정수입니다. 허용 목록과 단계 한도는 앱의 제어이며 모델의 보안 능력을 뜻하지 않습니다. 일반 도구 선택률·다중 에이전트·운영용 권한 분리는 측정하지 않았습니다. 첫 프롬프트에서는 재고를 읽은 뒤에도 모델이 같은 도구를 반복 선택했습니다. 이 때문에 도구 결과를 별도 문장으로 제공했고, 모델의 종료 판단과 무관하게 단계 상한을 유지했습니다.

**이해 확인:** 사용자가 화면에서 ‘재고’와 ‘영업시간’ 중 하나를 누른다면? 어떤 DB 조회를 할지 이미 정해지므로 일반 API가 더 단순합니다.

Floci 2.6.0 구현 문서: [dynamodb](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md)
