---
title: "실습 33 · 앨범별 FIFO: 같은 편집 번호를 다시 보내면?"
description: "같은 큐를 쓰는 앨범 A와 B에 편집 1·2번을 보냅니다. A의 1번만 재전송한 뒤 어느 앨범의 기록이 빠졌는지 살펴봅니다."
weight: 33
url: /lab-33-fifo-groups.html
---

같은 큐를 쓰는 앨범 A와 B에 편집 1·2번을 보냅니다. A의 1번만 재전송한 뒤 어느 앨범의 기록이 빠졌는지 살펴봅니다.

## 설계 선택과 호출 흐름 {#flow}

1. `CreateQueue`로 이름이 `.fifo`로 끝나는 큐를 만듭니다. `FifoQueue=true`, `DeduplicationScope=messageGroup`, `FifoThroughputLimit=perMessageGroupId`를 지정합니다.
2. `SendMessage`의 `MessageGroupId`에는 앨범, `MessageDeduplicationId`에는 편집 번호를 넣습니다. A1 → B1 → A1(재전송) → B2 → A2 순으로 보냅니다. B1은 번호만 같고 그룹이 다른 대조군입니다.
3. `ReceiveMessage`에서 그룹 속성과 본문을 한 건씩 읽고 매번 `DeleteMessage`로 다음 기록을 풀어 줍니다. A와 B 각각에서 `edit-1`, `edit-2`가 한 번씩 순서대로 나오는지, 다섯 번째 수신이 비는지 검사합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_CreateQueue.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/33-fifo-groups.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 33-fifo-groups.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/33-fifo-groups.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/33-fifo-groups.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 11:46:55 KST] GET /_floci/health
RESULT: 전송 5건; 앨범별 수신 {'A': ['A/edit-1', 'A/edit-2'], 'B': ['B/edit-1', 'B/edit-2']}
PASS: A의 재전송만 빠지고 B의 같은 번호는 남았습니다
CLEAN: FIFO 큐 없음
```

## 결과 읽기와 정리 {#cleanup}

판정 대상은 그룹 안의 순서입니다. 두 그룹이 서로 어떤 순서로 섞이는지는 채점하지 않습니다. 같은 ID를 다시 보낼 때의 중복 제거 기간은 5분이며, 큐 전체를 범위로 쓰는 기본 설정이나 소비자의 중복 처리까지 시험하지 않습니다.

**이해 확인:** B의 1번은 왜 A의 재전송과 함께 사라지지 않을까요? 답: 이 큐는 그룹마다 중복 ID를 따로 기억합니다. A 안에서 다시 쓴 1번은 중복이지만 B에서 처음 쓴 1번은 별도 메시지입니다.

Floci 2.6.0 구현 문서: [sqs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md)
