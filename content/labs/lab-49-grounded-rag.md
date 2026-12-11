---
title: "실습 49 · RAG: 정책 문서가 바뀌면 답과 출처도 바뀔까?"
description: "매장 고객이 반품 기한을 물었습니다. 외운 지식으로 답하지 않고 최신 정책을 검색해 작은 언어 모델에 넣습니다. 같은 질문을 그대로 두고 문서만 바꿔 봅니다."
weight: 49
url: /lab-49-grounded-rag.html
---

매장 고객이 반품 기한을 물었습니다. 외운 지식으로 답하지 않고 최신 정책을 검색해 작은 언어 모델에 넣습니다. 같은 질문을 그대로 두고 문서만 바꿔 봅니다.

## 설계 선택과 호출 흐름 {#flow}

**흐름:** 정책 작성자 → S3 문서 → 단어 일치 검색 → 질문과 근거를 담은 프롬프트 → 로컬 언어 모델 → 앱이 근거 키와 해시를 붙인 응답.

1. 검색기가 반품·배송 문서 두 개를 읽습니다. 질문의 업무 단어와 겹치는 문서가 없으면 모델을 호출하지 않습니다.
2. 반품 기한이 17일인 버전과 43일로 바꾼 버전에 똑같은 질문을 합니다. 정답 후보 목록 없이 모델이 생성한 숫자를 검사합니다.
3. 응답의 출처 키로 문서를 다시 내려받습니다. 답에 붙은 해시가 원문과 일치해야 합니다. 문서를 바꾸기 전과 후의 해시는 달라야 합니다. [검색·증강·생성의 구분](https://learn.microsoft.com/en-us/azure/databricks/generative-ai/retrieval-augmented-generation)

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-how-retrieval.html)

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

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/49-grounded-rag.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 49-grounded-rag.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/49-grounded-rag.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

{{< lab-script "series/ai_local.py" "로컬 모델 호출 전체 코드" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/49-grounded-rag.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 12:55:15 KST] GET /_floci/health
observed: model output = "17"
observed: answer = 17 source = policies/return.txt sha256 = a1381f8b9b6439f989c94aa05510c02e145abd4cdf58e2327844634b269619e3
observed: model output = "43"
observed: answer = 43 source = policies/return.txt sha256 = d33676c5229a098c2e460707842fa3696c5944651d5801550e3de06337d64fab
RESULT: same question -> 17 then 43; source digest changed
PASS: warranty -> no evidence, no model call; both cited documents matched at read-back
observed: 404
CLEAN: policy bucket absent
```

## 결과 읽기와 정리 {#cleanup}

검색은 두 합성 문서에 대한 어휘 일치입니다. 벡터 검색·권한 필터·실제 Bedrock Knowledge Base가 아닙니다. 출처는 모델이 지어낸 링크가 아니라 앱이 검색 결과에 붙인 것입니다. 이 비교는 이 질문에서의 근거 사용을 보여 주며 일반적인 환각 방지를 보장하지 않습니다.

**이해 확인:** 모든 질문에 무조건 가장 가까운 문서를 주면 어떻게 될까요? 관련 문서가 없는 질문까지 정책 답변처럼 보일 수 있습니다.

Floci 2.6.0 구현 문서: [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md)
