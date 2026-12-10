---
title: "실습 5 · 한 작업을 보낼 때와 두 구독자에게 알릴 때"
linkTitle: "실습 5 · 한 작업을 보낼 때와 두 구독자에게 알릴 때"
description: 같은 사진 ID를 큐에 직접 보낼 때와 SNS 토픽에 한 번 발행할 때 받는 곳이 어떻게 달라지는지 비교합니다.
weight: 5
url: /lab-05-sns-sqs.html
---

같은 사진 ID를 큐에 직접 보낼 때와 SNS 토픽에 한 번 발행할 때 받는 곳이 어떻게 달라지는지 비교합니다.

## 무엇을 비교하나? {#flow}

1. 전용 토픽에 인덱싱 큐와 감사 큐를 구독시킵니다. 두 큐는 서로 다른 소비자를 나타냅니다.
2. 인덱싱 큐에 직접 보낸 메시지를 읽고 삭제합니다. 감사 큐는 이 메시지를 받지 않아야 합니다.
3. 토픽에 한 번 발행합니다. 각 큐에서 SNS 알림 본문의 사진 ID와 발행 메시지 ID를 모두 확인한 뒤 삭제합니다.

## 직접 따라 하기 {#run}

터미널 A에서 [기존 Floci 연결 방법]({{< relref "install.md#connect" >}})대로 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 스크립트는 `127.0.0.1:4566`의 Floci 2.6.0인지 확인한 뒤 실행하며 실제 AWS 키는 필요 없습니다. [공통 연결 파일](labs/series/floci_lab.py)과 [이번 실습 코드](labs/series/05-sns-sqs.py)를 같은 폴더에 각각 `floci_lab.py`와 `05-sns-sqs.py`로 저장합니다. Python 3의 가상환경에서 다음과 같이 실행하세요. 격리 환경이라면 SDK를 먼저 준비합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 05-sns-sqs.py
```

## 실습에 사용한 스크립트 {#scripts}

첫 번째 파일은 직접 실행하는 코드이고, `floci_lab.py`는 옆에 두고 불러오는 공통 파일입니다. 파일명을 펼치면 전체 코드를 볼 수 있습니다.

{{< lab-script "series/05-sns-sqs.py" "이번 실습의 실행·검증 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 연결과 호출 시각 기록에 쓰는 공통 코드" >}}

## 실제 호출과 결과 {#result}

다음은 같은 실행에서 기록한 한국 시각(KST), SDK 메서드·인자, 확인한 값입니다. 매번 새 실습 이름을 쓰므로 그대로 입력할 필요는 없습니다. [전체 실행 기록](labs/series/05-sns-sqs.txt)

```text
[2026-12-11 05:22:02 KST] GET /_floci/health
Floci 2.6.0 UP; lab = photo-6169e749bb7a
[2026-12-11 05:22:02 KST] create_topic {"Name": "photo-6169e749bb7a"}
[2026-12-11 05:22:02 KST] create_queue {"QueueName": "photo-6169e749bb7a-index"}
[2026-12-11 05:22:02 KST] get_queue_attributes {"QueueUrl": "http://127.0.0.1:4566/000000000000/photo-6169e749bb7a-index", "AttributeNames": ["QueueArn"]}
[2026-12-11 05:22:02 KST] subscribe {"TopicArn": "arn:aws:sns:us-east-1:000000000000:photo-6169e749bb7a", "Protocol": "sqs", "Endpoint": "arn:aws:sqs:us-east-1:000000000000:photo-6169e749bb7a-index"}
[2026-12-11 05:22:02 KST] create_queue {"QueueName": "photo-6169e749bb7a-audit"}
[2026-12-11 05:22:02 KST] get_queue_attributes {"QueueUrl": "http://127.0.0.1:4566/000000000000/photo-6169e749bb7a-audit", "AttributeNames": ["QueueArn"]}
[2026-12-11 05:22:02 KST] subscribe {"TopicArn": "arn:aws:sns:us-east-1:000000000000:photo-6169e749bb7a", "Protocol": "sqs", "Endpoint": "arn:aws:sqs:us-east-1:000000000000:photo-6169e749bb7a-audit"}
[2026-12-11 05:22:02 KST] send_message {"QueueUrl": "http://127.0.0.1:4566/000000000000/photo-6169e749bb7a-index", "MessageBody": "photo-6169e749bb7a"}
[2026-12-11 05:22:02 KST] receive_message {"QueueUrl": "http://127.0.0.1:4566/000000000000/photo-6169e749bb7a-index", "WaitTimeSeconds": 1}
[2026-12-11 05:22:02 KST] delete_message {"QueueUrl": "http://127.0.0.1:4566/000000000000/photo-6169e749bb7a-index", "ReceiptHandle": "<handle>"}
[2026-12-11 05:22:02 KST] receive_message {"QueueUrl": "http://127.0.0.1:4566/000000000000/photo-6169e749bb7a-audit", "WaitTimeSeconds": 1}
direct: index=1 audit=0
[2026-12-11 05:22:03 KST] publish {"TopicArn": "arn:aws:sns:us-east-1:000000000000:photo-6169e749bb7a", "Message": "photo-6169e749bb7a"}
[2026-12-11 05:22:03 KST] receive_message {"QueueUrl": "http://127.0.0.1:4566/000000000000/photo-6169e749bb7a-index", "WaitTimeSeconds": 1}
subscription: photo-6169e749bb7a-index 70b7e7ef-6202-4972-965c-708f6e001e2e photo-6169e749bb7a
[2026-12-11 05:22:03 KST] delete_message {"QueueUrl": "http://127.0.0.1:4566/000000000000/photo-6169e749bb7a-index", "ReceiptHandle": "<handle>"}
[2026-12-11 05:22:03 KST] receive_message {"QueueUrl": "http://127.0.0.1:4566/000000000000/photo-6169e749bb7a-audit", "WaitTimeSeconds": 1}
subscription: photo-6169e749bb7a-audit 70b7e7ef-6202-4972-965c-708f6e001e2e photo-6169e749bb7a
[2026-12-11 05:22:03 KST] delete_message {"QueueUrl": "http://127.0.0.1:4566/000000000000/photo-6169e749bb7a-audit", "ReceiptHandle": "<handle>"}
PASS: one publish; same photo and SNS message ID in both queues
[2026-12-11 05:22:03 KST] unsubscribe {"SubscriptionArn": "arn:aws:sns:us-east-1:000000000000:photo-6169e749bb7a:b88064ca-0aa5-41e5-aec9-2d6e433af31b"}
[2026-12-11 05:22:03 KST] delete_queue {"QueueUrl": "http://127.0.0.1:4566/000000000000/photo-6169e749bb7a-audit"}
[2026-12-11 05:22:03 KST] unsubscribe {"SubscriptionArn": "arn:aws:sns:us-east-1:000000000000:photo-6169e749bb7a:fc9d9624-79ab-4c25-b1b6-f4c087de2965"}
[2026-12-11 05:22:03 KST] delete_queue {"QueueUrl": "http://127.0.0.1:4566/000000000000/photo-6169e749bb7a-index"}
[2026-12-11 05:22:03 KST] delete_topic {"TopicArn": "arn:aws:sns:us-east-1:000000000000:photo-6169e749bb7a"}
[2026-12-11 05:22:03 KST] list_queues {"QueueNamePrefix": "photo-6169e749bb7a"}
CLEAN: topic and both queues absent
```

## 정리와 해석 {#cleanup}

작업자 둘이 **한 큐를 공유**하는 경우와 **독립된 두 큐가 토픽을 구독**하는 경우는 다릅니다. 이번 실습은 후자의 두 사본을 검증합니다. `PASS`는 위 비교를 통과한 시점, `CLEAN`은 정리 확인 또는 읽기 전용 실습 종료 시점입니다.

Floci 2.6.0 구현 문서: [sns](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sns.md) · [sqs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md)
