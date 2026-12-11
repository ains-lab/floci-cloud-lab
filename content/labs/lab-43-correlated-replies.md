---
title: "실습 43 · 먼저 도착한 응답을 올바른 요청에 연결하기"
description: "사진 두 장의 처리 결과가 요청과 반대 순서로 돌아옵니다. 응답 큐의 도착 위치가 아니라 상관 ID로 원래 요청을 찾습니다."
weight: 43
url: /lab-43-correlated-replies.html
---

사진 두 장의 처리 결과가 요청과 반대 순서로 돌아옵니다. 응답 큐의 도착 위치가 아니라 상관 ID로 원래 요청을 찾습니다.

## 설계 선택과 호출 흐름 {#flow}

1. 호출자는 사진과 `correlationId`를 요청 큐에 보냅니다. 응답 큐는 두 요청이 공유합니다.
2. 작업자는 두 요청을 모은 뒤 두 번째 요청부터 응답합니다. 응답을 하나 보낼 때마다 호출자가 그 메시지를 읽도록 해 순서 역전을 의도적으로 만듭니다.
3. 호출자는 상관 ID로 응답을 정리하고, 각 ID가 가리키는 사진과 결과가 자기 요청표와 일치하는지 대조합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-temporary-queues.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/43-correlated-replies.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 43-correlated-replies.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/43-correlated-replies.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/43-correlated-replies.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 12:01:13 KST] GET /_floci/health
RESULT: request order=r1,r2; reply order=r2,r1
PASS: r1 maps to cover.png and r2 maps to portrait.png despite reversed completion
CLEAN: request queue and reply queue absent
```

## 결과 읽기와 정리 {#cleanup}

전용 임시 큐 라이브러리나 FIFO 보장을 사용하지 않았습니다. 두 번째 작업을 먼저 완료시키는 단일 프로세스로 역할을 나눴으며, 다중 호출자의 응답 분배나 타임아웃 후 취소는 별도 문제입니다.

**이해 확인:** 두 작업의 응답이 모두 왔다면 첫 응답을 첫 요청에 붙여도 될까요? 수신 순서가 다를 수 있으므로 업무 상관 ID로 연결해야 합니다.

Floci 2.6.0 구현 문서: [sqs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md)
