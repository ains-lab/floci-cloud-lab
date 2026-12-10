---
title: "실습 21 · 작업자가 재시작되면 사진 이벤트를 어디서부터 읽을까?"
description: "Kinesis 샤드에 A·B·C를 보내고 B까지 확인한 위치를 DynamoDB에 저장합니다. 새 프로세스가 그 위치를 읽어 B를 다시 보는 방식과 C부터 이어 읽는 방식을 대조합니다."
weight: 21
url: /lab-21-stream-checkpoint.html
---

Kinesis 샤드에 A·B·C를 보내고 B까지 확인한 위치를 DynamoDB에 저장합니다. 새 프로세스가 그 위치를 읽어 B를 다시 보는 방식과 C부터 이어 읽는 방식을 대조합니다.

## 어떤 API를 왜 연결할까? {#flow}

**운영 상황:** 사진 색인을 갱신하는 작업자가 배포 때문에 교체됐습니다. 맨 처음부터 읽으면 이미 반영한 작업을 반복하고, 최신 위치에서 시작하면 아직 처리하지 않은 작업을 건너뛸 수 있습니다. 그래서 작업자가 마지막으로 처리한 레코드의 순번을 별도 저장소에 기록합니다. 이것이 **체크포인트**입니다.

| 역할 | 호출 | 확인할 값 |
|---|---|---|
| 생산자 | 같은 파티션 키로 `PutRecord` 세 번 | A·B·C 각각의 `SequenceNumber` |
| 첫 작업자 | `GetShardIterator(TRIM_HORIZON)` → `GetRecords` → DynamoDB `PutItem` | A·B의 내용과 순번을 확인한 뒤 B의 순번 저장 |
| 새 작업자 | DynamoDB `GetItem` → 새로운 `GetShardIterator` | `AT_SEQUENCE_NUMBER`이면 B를 다시 읽고, `AFTER_SEQUENCE_NUMBER`이면 C를 읽음 |

새 작업자는 별도 Python 프로세스입니다. 스트림 이름과 샤드 ID만 넘기며, 이전 작업자의 읽기 핸들이나 B의 순번은 넘기지 않습니다. 마지막에는 새 작업자가 저장한 순번을 생산자가 받은 C의 순번과 비교합니다.

**운영 참고:** [AWS 설명 · 샤드에서 이어 읽을 위치 고르기](https://docs.aws.amazon.com/kinesis/latest/APIReference/API_GetShardIterator.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/21-stream-checkpoint.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 21-stream-checkpoint.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/21-stream-checkpoint.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/21-stream-checkpoint.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 06:19:30 KST] GET /_floci/health
[2026-12-11 06:19:30 KST] get_shard_iterator {"StreamName": "photo-b57ebc7783ea", "ShardId": "shardId-000000000000", "ShardIteratorType": "TRIM_HORIZON"}
RESULT: first reader checked A and B; checkpoint saved at B
[2026-12-11 06:19:31 KST] get_shard_iterator {"StreamName": "photo-b57ebc7783ea", "ShardId": "shardId-000000000000", "ShardIteratorType": "AT_SEQUENCE_NUMBER", "StartingSequenceNumber": "1796937449667"}
[2026-12-11 06:19:31 KST] get_shard_iterator {"StreamName": "photo-b57ebc7783ea", "ShardId": "shardId-000000000000", "ShardIteratorType": "AFTER_SEQUENCE_NUMBER", "StartingSequenceNumber": "1796937449667"}
RESULT: fresh reader: AT saved sequence = B; AFTER saved sequence = C
PASS: separate reader resumed after B and stored the producer sequence of C
observed: ResourceNotFoundException
observed: ResourceNotFoundException
CLEAN: stream and checkpoint table absent
```

## 결과 읽기와 정리 {#cleanup}

한 스트림·한 샤드·한 작업자의 순번 복구를 확인했습니다. 작업 프로세스 장애를 강제로 내거나 실제 색인을 갱신하지는 않았습니다. 업무 결과를 쓴 뒤 체크포인트를 쓰기 전에 죽으면 같은 작업이 다시 올 수 있습니다. [13번의 중복 처리 방지](lab-13-idempotent-worker.html)와 함께 보세요. 다중 작업자 임대, 샤드 분할, 정확히 한 번 처리는 이 실험의 보장이 아닙니다.

**이해 확인:** 재시작 시 B를 반드시 다시 읽어야 할까요? B까지 처리 완료를 기록했다면 C부터, B의 처리를 다시 점검하려면 B부터 읽습니다.

Floci 2.6.0 구현 문서: [Kinesis Data Streams](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/kinesis.md) · [DynamoDB](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md)
