---
title: "실습 34 · 작업자가 멈추면 같은 사진을 누가 이어받을까?"
description: "A가 받은 크기 조정 작업은 지우지 않고 둡니다. 그사이 B가 별도 색인 작업을 받을 수 있는지, 임대가 끝나면 원래 사진이 어떤 수신 정보로 돌아오는지 비교합니다."
weight: 34
url: /lab-34-visibility-lease.html
---

A가 받은 크기 조정 작업은 지우지 않고 둡니다. 그사이 B가 별도 색인 작업을 받을 수 있는지, 임대가 끝나면 원래 사진이 어떤 수신 정보로 돌아오는지 비교합니다.

## 설계 선택과 호출 흐름 {#flow}

1. 표준 큐에 `SendMessage`로 `/resize` 작업을 넣습니다. 소비자 A가 `ReceiveMessage(VisibilityTimeout=30)`로 받은 본문·메시지 ID·첫 수신 횟수를 확인합니다. 아직 삭제하지 않습니다.
2. 같은 큐에 `/index`를 추가합니다. B가 이 대조 작업을 받아 지운 후 한 번 더 폴링합니다. 빈 응답만 보는 대신, B가 다른 작업은 실제로 처리했다는 점에 주목합니다.
3. A의 `ChangeMessageVisibility`로 남은 임대를 1초로 줄이고 그대로 만료시킵니다. B가 원본과 같은 본문·ID, 수신 횟수 2, 바뀐 `ReceiptHandle`을 받는지 검사합니다. 최신 핸들로 `DeleteMessage`한 뒤 대기 중인 건수와 처리 중인 건수가 모두 0인지 확인합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/34-visibility-lease.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 34-visibility-lease.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/34-visibility-lease.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/34-visibility-lease.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 11:47:52 KST] GET /_floci/health
RESULT: 임대 중 B=photo-c19e3d316097/index; 만료 후 B=photo-c19e3d316097/resize; 수신 횟수=2
PASS: B가 다른 작업을 처리한 뒤 원래 사진을 새 핸들로 삭제했습니다
CLEAN: 작업 큐 없음
```

## 결과 읽기와 정리 {#cleanup}

두 로컬 클라이언트를 차례로 호출해 작업자 중단을 재현합니다. AWS 표준 큐는 최소 한 번 전달 방식이며 가시성 제한은 분산 잠금이 아닙니다. 운영에서는 중복 처리에 대비하고, 큐의 근사 건수를 즉시 일치해야 하는 판정 기준으로 쓰지 않습니다.

**이해 확인:** 재수신 때 메시지 ID가 같다면 A의 예전 핸들로 지워도 될까요? 답: 아닙니다. ID는 같은 작업임을 나타내지만 핸들은 수신할 때마다 바뀝니다. 오래된 핸들로 삭제를 요청해도 메시지가 남을 수 있으므로 B가 방금 받은 핸들을 씁니다.

Floci 2.6.0 구현 문서: [sqs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md)
