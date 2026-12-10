---
title: "실습 13 · 같은 사진 작업이 두 번 도착하면?"
description: "SQS 메시지는 두 개지만 사진 작업은 하나입니다. DynamoDB가 첫 처리 기록을 덮어쓰지 않는지 확인합니다."
weight: 13
url: /lab-13-idempotent-worker.html
---

SQS 메시지는 두 개지만 사진 작업은 하나입니다. DynamoDB가 첫 처리 기록을 덮어쓰지 않는지 확인합니다.

## 어떤 API를 왜 연결할까? {#flow}

사진 앱의 전송 버튼을 두 번 눌렀다고 생각해 보세요. **메시지 ID**는 전송 한 건을, **작업 ID**는 만들려는 썸네일 한 건을 가리킵니다. 메시지 ID만 비교하면 이 두 요청이 서로 무관해 보입니다.

| 단계 | 누가 호출하나 | 대조할 값 |
|---|---|---|
| 발행 | 생산자 코드 → SQS `SendMessage` 두 번 | 같은 본문(작업 ID), 서로 다른 메시지 ID |
| 기록 | 소비자 코드 → DynamoDB `PutItem` | 작업 ID가 없을 때만 첫 메시지 ID 저장 |
| 확인·승인 | 소비자 코드 → SQS `DeleteMessage`, DynamoDB `GetItem` | 조건 거부는 이미 기록한 작업으로 처리하고 첫 ID가 남았는지 확인 |

[실습 4](lab-04-dynamodb.html#result)에서는 기존 상태를 **바꾸는 것**이 목적이었습니다. 여기서는 반대로 같은 키를 **바꾸지 않는 것**이 성공입니다. 조건 검사와 쓰기를 하나의 `PutItem`에 담습니다.

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/13-idempotent-worker.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 13-idempotent-worker.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/13-idempotent-worker.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/13-idempotent-worker.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 05:53:21 KST] GET /_floci/health
[2026-12-11 05:53:21 KST] put_item {"TableName": "photo-df9eb30a0ddc", "Item": {"jobId": {"S": "photo-df9eb30a0ddc-thumbnail"}, "firstMessage": {"S": "023e0c1c-0d72-43ad-9618-50d459336a25"}}, "ConditionExpression": "attribute_not_exists(jobId)"}
[2026-12-11 05:53:21 KST] put_item {"TableName": "photo-df9eb30a0ddc", "Item": {"jobId": {"S": "photo-df9eb30a0ddc-thumbnail"}, "firstMessage": {"S": "090e0ef3-8986-4e21-ae8d-3fc4a7f72393"}}, "ConditionExpression": "attribute_not_exists(jobId)"}
observed: ConditionalCheckFailedException
[2026-12-11 05:53:21 KST] get_item {"TableName": "photo-df9eb30a0ddc", "Key": {"jobId": {"S": "photo-df9eb30a0ddc-thumbnail"}}, "ConsistentRead": true}
RESULT: different SQS IDs = 2; inserted = 1; rejected = 1
PASS: original message ID retained for the same job
observed: ResourceNotFoundException
CLEAN: queue and table absent
```

## 결과 읽기와 정리 {#cleanup}

서로 다른 SQS 메시지를 **의도적으로 두 번 보냈습니다.** SQS가 스스로 재전달한 사례는 아닙니다. `ConditionalCheckFailedException`만 중복으로 처리하고 다른 오류에서는 메시지를 승인하지 않습니다. 끝에서 전용 큐와 테이블을 삭제하고 다시 조회합니다. 여기서 보호한 것은 테이블 기록 한 건이며, 외부 메일 발송까지 정확히 한 번 된다는 뜻은 아닙니다.

**이해 확인:** 기본 키로 작업 ID 대신 SQS 메시지 ID를 쓰면 어떻게 될까요? 두 ID가 다르므로 두 번째 쓰기도 조건을 통과합니다.

Floci 2.6.0 구현 문서: [SQS](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md) · [DynamoDB](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md)
