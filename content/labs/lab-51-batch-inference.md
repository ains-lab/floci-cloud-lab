---
title: "실습 51 · 배치 추론: 밤새 들어온 리뷰와 결과를 요청 ID로 맞추기"
description: "고객이 기다릴 필요가 없는 리뷰 분류를 묶어서 처리합니다. 작업자가 뒤에서부터 읽어도 어떤 결과가 어떤 리뷰의 것인지 찾고, 빈 리뷰는 오류 파일에서 따로 확인합니다."
weight: 51
url: /lab-51-batch-inference.html
---

고객이 기다릴 필요가 없는 리뷰 분류를 묶어서 처리합니다. 작업자가 뒤에서부터 읽어도 어떤 결과가 어떤 리뷰의 것인지 찾고, 빈 리뷰는 오류 파일에서 따로 확인합니다.

## 설계 선택과 호출 흐름 {#flow}

**흐름:** 입력 JSONL(S3) → 배치 작업자 → 로컬 모델 → 정상 결과와 오류를 별도의 S3 객체에 기록 → 독립 소비자가 요청 ID로 결합.

1. 요청 ID가 서로 다른 긍정·부정 리뷰와 빈 입력을 저장합니다. 입력만 올라간 시점에는 결과 파일이 없습니다.
2. 작업자가 파일에서 레코드를 역순으로 읽습니다. 빈 리뷰에는 추론을 요청하지 않고, 나머지는 모델이 `positive` 또는 `negative`를 생성합니다.
3. 결과와 오류를 다시 내려받아 입력 ID를 빠짐없이 한 번씩 처리했는지 확인합니다. 앞에서부터 단순히 짝지으면 정상 두 건의 결과가 뒤바뀌는 대조도 확인합니다. [OpenAI Batch의 custom_id](https://platform.openai.com/docs/guides/batch)

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/sagemaker/latest/dg/batch-transform.html)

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

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/51-batch-inference.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 51-batch-inference.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/51-batch-inference.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

{{< lab-script "series/ai_local.py" "로컬 모델 호출 전체 코드" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/51-batch-inference.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 12:59:55 KST] GET /_floci/health
observed: 404
observed: model output = "negative"
observed: model output = "positive"
RESULT: output order r-2=negative, r-7=positive; r-9=empty_text; model calls=2
PASS: positional join mislabels both reviews; ID join restores both results
observed: 404
CLEAN: batch inputs, outputs and bucket removed
```

## 결과 읽기와 정리 {#cleanup}

배치 작업자는 이 스크립트에서 명시적으로 시작하는 로컬 코드이고 실제 모델은 두 번 호출합니다. 관리형 Batch API·자동 스케줄러·비용 할인이나 병렬 처리량은 시험하지 않았습니다.

**이해 확인:** 실패한 한 건 때문에 전체 결과를 버려야 할까요? 안정적인 ID와 별도 오류 파일이 있으면 고친 입력만 다시 보낼 수 있습니다. 여기서는 오류 분리까지 검사합니다.

Floci 2.6.0 구현 문서: [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md)
