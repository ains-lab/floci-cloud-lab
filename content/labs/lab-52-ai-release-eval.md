---
title: "실습 52 · AI 배포 전 평가: 정상 응답을 내는 잘못된 변경 막기"
description: "지원팀 정책을 고쳤더니 API는 계속 성공하지만 한 상품의 반품 기한이 틀립니다. 배포 전에 같은 질문과 정답표로 운영판과 변경안을 비교하고, 실제로 어느 버전을 가리키고 있는지 읽습니다."
weight: 52
url: /lab-52-ai-release-eval.html
---

지원팀 정책을 고쳤더니 API는 계속 성공하지만 한 상품의 반품 기한이 틀립니다. 배포 전에 같은 질문과 정답표로 운영판과 변경안을 비교하고, 실제로 어느 버전을 가리키고 있는지 읽습니다.

## 설계 선택과 호출 흐름 {#flow}

**흐름:** 고정된 평가셋 → 운영판·변경안의 정책 문서(S3) → 같은 모델과 프롬프트 → 사례별 정확 일치 비교 → 합격한 버전만 선택할 수 있는 배포 포인터.

1. 세 합성 상품의 정답표를 만듭니다. 운영판과 변경안은 내용 한 줄만 다릅니다. 같은 질문·같은 CPU 모델·같은 출력 형식으로 둘 모두 실행합니다. 정답표는 프롬프트에 넣지 않습니다.
2. HTTP 호출이 성공하고 숫자 문법을 통과한 응답이라도 정답표와 다르면 실패입니다. 상품별 예상·관측값과 성공 여부를 기록합니다.
3. 이 소규모 정책 평가의 승격 조건은 세 건 모두 일치입니다. 오류가 있는 변경안은 거절하고, S3의 현재 포인터와 평가 보고서를 다시 읽습니다. [오프라인 평가 원칙](https://platform.openai.com/docs/guides/evaluation-best-practices)

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-evaluation-prompt-retrieve-generate.html)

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

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/52-ai-release-eval.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 52-ai-release-eval.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/52-ai-release-eval.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

{{< lab-script "series/ai_local.py" "로컬 모델 호출 전체 코드" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/52-ai-release-eval.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 13:00:51 KST] GET /_floci/health
observed: model output = "23"
observed: stable lamp expected 23 got 23
observed: model output = "41"
observed: stable mug expected 41 got 41
observed: model output = "62"
observed: stable clock expected 62 got 62
observed: model output = "23"
observed: candidate lamp expected 23 got 23
observed: model output = "14"
observed: candidate mug expected 41 got 14
observed: model output = "62"
observed: candidate clock expected 62 got 62
RESULT: stable 3/3; candidate 2/3; all six model responses were numeric
PASS: candidate rejected on mug; stored report matches and active pointer is stable
observed: 404
CLEAN: fixtures, report, pointer and bucket absent
```

## 결과 읽기와 정리 {#cleanup}

운영자가 일부러 한 줄을 잘못 바꾼 교육용 회귀입니다. 모델 가중치를 변경한 실험이 아니며, 세 합성 문항은 한국어 품질·모델 전반의 정확도·운영 오류율을 추정할 수 있는 표본이 아닙니다. 포인터는 버전 문자열이며 실제 AWS 트래픽을 전환하지 않습니다.

**이해 확인:** 두 판본의 응답이 전부 숫자였다면 변경안을 통과시켜도 될까요? 출력 규격과 업무 정답은 별개입니다. 변경을 거절한 뒤에는 실제 포인터도 확인해야 합니다.

Floci 2.6.0 구현 문서: [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md)
