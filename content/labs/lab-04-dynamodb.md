---
title: "실습 4 · DynamoDB에 사진 처리 상태 기록하기"
linkTitle: "실습 4 · DynamoDB에 사진 처리 상태 기록하기"
description: 한 사진 ID로 등록한 상태가 대기에서 완료로 바뀌는지 다시 읽어 봅니다.
weight: 4
url: /lab-04-dynamodb.html
---

한 사진 ID로 등록한 상태가 대기에서 완료로 바뀌는지 다시 읽어 봅니다.

## 무엇을 비교하나? {#flow}

1. 사진 ID를 기본 키로 쓰는 전용 테이블을 만듭니다. 사진 파일 자체는 저장하지 않습니다.
2. `PutItem`으로 `queued`를 쓰고 일관된 읽기로 확인합니다. 같은 키에 `UpdateItem`을 호출해 `ready`로 바꿉니다.
3. 다시 읽은 키와 상태를 대조합니다. 항목을 삭제한 뒤 같은 키가 비어 있는지, 테이블까지 지운 뒤 조회가 실패하는지 검사합니다.

## 직접 따라 하기 {#run}

터미널 A에서 [기존 Floci 연결 방법]({{< relref "install.md#connect" >}})대로 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 스크립트는 `127.0.0.1:4566`의 Floci 2.6.0인지 확인한 뒤 실행하며 실제 AWS 키는 필요 없습니다. [공통 연결 파일](labs/series/floci_lab.py)과 [이번 실습 코드](labs/series/04-dynamodb.py)를 같은 폴더에 각각 `floci_lab.py`와 `04-dynamodb.py`로 저장합니다. Python 3의 가상환경에서 다음과 같이 실행하세요. 격리 환경이라면 SDK를 먼저 준비합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 04-dynamodb.py
```

## 실습에 사용한 스크립트 {#scripts}

첫 번째 파일은 직접 실행하는 코드이고, `floci_lab.py`는 옆에 두고 불러오는 공통 파일입니다. 파일명을 펼치면 전체 코드를 볼 수 있습니다.

{{< lab-script "series/04-dynamodb.py" "이번 실습의 실행·검증 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 연결과 호출 시각 기록에 쓰는 공통 코드" >}}

## 실제 호출과 결과 {#result}

다음은 같은 실행에서 기록한 한국 시각(KST), SDK 메서드·인자, 확인한 값입니다. 매번 새 실습 이름을 쓰므로 그대로 입력할 필요는 없습니다. [전체 실행 기록](labs/series/04-dynamodb.txt)

```text
[2026-12-11 05:19:52 KST] GET /_floci/health
Floci 2.6.0 UP; lab = photo-bd965681dd67
[2026-12-11 05:19:52 KST] create_table {"TableName": "photo-bd965681dd67", "BillingMode": "PAY_PER_REQUEST", "KeySchema": [{"AttributeName": "photoId", "KeyType": "HASH"}], "AttributeDefinitions": [{"AttributeName": "photoId", "AttributeType": "S"}]}
[2026-12-11 05:19:52 KST] put_item {"TableName": "photo-bd965681dd67", "Item": {"photoId": {"S": "photo-bd965681dd67"}, "state": {"S": "queued"}}}
[2026-12-11 05:19:52 KST] get_item {"TableName": "photo-bd965681dd67", "Key": {"photoId": {"S": "photo-bd965681dd67"}}, "ConsistentRead": true}
read: photo-bd965681dd67 queued
[2026-12-11 05:19:52 KST] update_item {"TableName": "photo-bd965681dd67", "Key": {"photoId": {"S": "photo-bd965681dd67"}}, "UpdateExpression": "SET #s = :next", "ExpressionAttributeNames": {"#s": "state"}, "ExpressionAttributeValues": {":next": {"S": "ready"}}}
[2026-12-11 05:19:52 KST] get_item {"TableName": "photo-bd965681dd67", "Key": {"photoId": {"S": "photo-bd965681dd67"}}, "ConsistentRead": true}
read: photo-bd965681dd67 ready
PASS: same photo ID; queued -> ready
[2026-12-11 05:19:52 KST] delete_item {"TableName": "photo-bd965681dd67", "Key": {"photoId": {"S": "photo-bd965681dd67"}}}
[2026-12-11 05:19:52 KST] get_item {"TableName": "photo-bd965681dd67", "Key": {"photoId": {"S": "photo-bd965681dd67"}}, "ConsistentRead": true}
[2026-12-11 05:19:52 KST] delete_table {"TableName": "photo-bd965681dd67"}
[2026-12-11 05:19:52 KST] describe_table {"TableName": "photo-bd965681dd67"}
observed: ResourceNotFoundException
CLEAN: item and table absent
```

## 정리와 해석 {#cleanup}

`ready`는 이번 스크립트가 기록한 값입니다. Lambda가 이 표를 자동으로 갱신했다는 뜻은 아닙니다. `PASS`는 위 비교를 통과한 시점, `CLEAN`은 정리 확인 또는 읽기 전용 실습 종료 시점입니다.

Floci 2.6.0 구현 문서: [dynamodb](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md)
