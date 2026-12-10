---
title: "실습 6 · 사진 이벤트만 골라 큐에 보내기"
linkTitle: "실습 6 · 사진 이벤트만 골라 큐에 보내기"
description: 같은 버스에 문서와 사진 이벤트를 보내고, 사진만 SQS에 도착하는지 확인합니다.
weight: 6
url: /lab-06-eventbridge.html
---

같은 버스에 문서와 사진 이벤트를 보내고, 사진만 SQS에 도착하는지 확인합니다.

## 무엇을 비교하나? {#flow}

1. 전용 이벤트 버스에 `source=photo.lab`, `detail-type=PhotoReady` 규칙을 만듭니다.
2. 같은 출처에서 `DocumentReady`와 `PhotoReady`를 한 번씩 보냅니다. 이벤트 접수 건수와 대상 큐 배달 건수는 다른 값입니다.
3. 큐에서 유형과 사진 ID를 확인한 뒤 삭제합니다. 추가 수신 시간 안에 문서 이벤트가 오지 않았는지도 확인합니다.

## 직접 따라 하기 {#run}

터미널 A에서 [기존 Floci 연결 방법]({{< relref "install.md#connect" >}})대로 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 스크립트는 `127.0.0.1:4566`의 Floci 2.6.0인지 확인한 뒤 실행하며 실제 AWS 키는 필요 없습니다. [공통 연결 파일](labs/series/floci_lab.py)과 [이번 실습 코드](labs/series/06-eventbridge.py)를 같은 폴더에 각각 `floci_lab.py`와 `06-eventbridge.py`로 저장합니다. Python 3의 가상환경에서 다음과 같이 실행하세요. 격리 환경이라면 SDK를 먼저 준비합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 06-eventbridge.py
```

## 실습에 사용한 스크립트 {#scripts}

첫 번째 파일은 직접 실행하는 코드이고, `floci_lab.py`는 옆에 두고 불러오는 공통 파일입니다. 파일명을 펼치면 전체 코드를 볼 수 있습니다.

{{< lab-script "series/06-eventbridge.py" "이번 실습의 실행·검증 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 연결과 호출 시각 기록에 쓰는 공통 코드" >}}

## 실제 호출과 결과 {#result}

다음은 같은 실행에서 기록한 한국 시각(KST), SDK 메서드·인자, 확인한 값입니다. 매번 새 실습 이름을 쓰므로 그대로 입력할 필요는 없습니다. [전체 실행 기록](labs/series/06-eventbridge.txt)

```text
[2026-12-11 05:23:16 KST] GET /_floci/health
Floci 2.6.0 UP; lab = photo-0c6f4c5f4ad4
[2026-12-11 05:23:16 KST] create_queue {"QueueName": "photo-0c6f4c5f4ad4"}
[2026-12-11 05:23:16 KST] get_queue_attributes {"QueueUrl": "http://127.0.0.1:4566/000000000000/photo-0c6f4c5f4ad4", "AttributeNames": ["QueueArn"]}
[2026-12-11 05:23:16 KST] create_event_bus {"Name": "photo-0c6f4c5f4ad4"}
[2026-12-11 05:23:16 KST] put_rule {"Name": "photo-0c6f4c5f4ad4", "EventBusName": "photo-0c6f4c5f4ad4", "EventPattern": "{\"source\": [\"photo.lab\"], \"detail-type\": [\"PhotoReady\"]}"}
[2026-12-11 05:23:16 KST] put_targets {"Rule": "photo-0c6f4c5f4ad4", "EventBusName": "photo-0c6f4c5f4ad4", "Targets": [{"Id": "queue", "Arn": "arn:aws:sqs:us-east-1:000000000000:photo-0c6f4c5f4ad4"}]}
[2026-12-11 05:23:16 KST] put_events {"Entries": [{"EventBusName": "photo-0c6f4c5f4ad4", "Source": "photo.lab", "DetailType": "DocumentReady", "Detail": "{\"id\": \"photo-0c6f4c5f4ad4\"}"}, {"EventBusName": "photo-0c6f4c5f4ad4", "Source": "photo.lab", "DetailType": "PhotoReady", "Detail": "{\"id\": \"photo-0c6f4c5f4ad4\"}"}]}
accepted: 2
[2026-12-11 05:23:16 KST] receive_message {"QueueUrl": "http://127.0.0.1:4566/000000000000/photo-0c6f4c5f4ad4", "MaxNumberOfMessages": 10, "WaitTimeSeconds": 2}
delivered: PhotoReady photo-0c6f4c5f4ad4
[2026-12-11 05:23:16 KST] delete_message {"QueueUrl": "http://127.0.0.1:4566/000000000000/photo-0c6f4c5f4ad4", "ReceiptHandle": "<handle>"}
[2026-12-11 05:23:16 KST] receive_message {"QueueUrl": "http://127.0.0.1:4566/000000000000/photo-0c6f4c5f4ad4", "WaitTimeSeconds": 2}
PASS: accepted 2; observed PhotoReady only
[2026-12-11 05:23:18 KST] remove_targets {"Rule": "photo-0c6f4c5f4ad4", "EventBusName": "photo-0c6f4c5f4ad4", "Ids": ["queue"]}
[2026-12-11 05:23:18 KST] delete_rule {"Name": "photo-0c6f4c5f4ad4", "EventBusName": "photo-0c6f4c5f4ad4"}
[2026-12-11 05:23:18 KST] delete_event_bus {"Name": "photo-0c6f4c5f4ad4"}
[2026-12-11 05:23:18 KST] delete_queue {"QueueUrl": "http://127.0.0.1:4566/000000000000/photo-0c6f4c5f4ad4"}
[2026-12-11 05:23:18 KST] describe_event_bus {"Name": "photo-0c6f4c5f4ad4"}
observed: ResourceNotFoundException
[2026-12-11 05:23:18 KST] list_queues {"QueueNamePrefix": "photo-0c6f4c5f4ad4"}
CLEAN: event bus and queue absent
```

## 정리와 해석 {#cleanup}

빈 수신 한 번은 무기한 미배달의 증명은 아닙니다. 이 실습에서는 같은 요청에서 접수된 두 이벤트 중 관찰 구간에 일치한 것만 배달됐는지 봅니다. `PASS`는 위 비교를 통과한 시점, `CLEAN`은 정리 확인 또는 읽기 전용 실습 종료 시점입니다.

Floci 2.6.0 구현 문서: [eventbridge](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/eventbridge.md) · [sqs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md)
