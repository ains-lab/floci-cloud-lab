---
title: "Kinesis"
linkTitle: "조정 · 공식표 023"
description: "연이어 들어오는 이벤트를 보관하고 여러 소비자가 각자 읽던 위치에서 이어 읽을 때 씁니다."
role: "coordinate"
api: "PutRecord · GetRecords"
keywordsText: "조정 데이터 스트림, 레코드의 파티션 키, 읽는 쪽의 샤드 이터레이터를 준비합니다. PutRecord에 주문 ID를 파티션 키로 넣어 전송하고 샤드 이터레이터로 GetRecords를 호출합니다. 읽은 레코드의 데이터와 순서 번호를 확인합니다. 소비자가 마지막으로 처리한 순서 번호를 DynamoDB에 보관합니다. 재시작 후 그 다음부터 읽도록 하면 처리한 범위를 추적할 수 있습니다. "
weight: 23
url: /resources/kinesis.html
---

## 최소 구성 {#setup}

데이터 스트림, 레코드의 파티션 키, 읽는 쪽의 샤드 이터레이터를 준비합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`PutRecord`에 주문 ID를 파티션 키로 넣어 전송하고 샤드 이터레이터로 `GetRecords`를 호출합니다. 읽은 레코드의 데이터와 순서 번호를 확인합니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws kinesis list-streams --query StreamNames
```

## 응용과 연계 {#apply}

소비자가 마지막으로 처리한 순서 번호를 DynamoDB에 보관합니다. 재시작 후 그 다음부터 읽도록 하면 처리한 범위를 추적할 수 있습니다.

함께 읽기: [DynamoDB]({{< relref "resources/dynamodb.md" >}}) · [Managed Service for Apache Flink]({{< relref "resources/managed-service-for-apache-flink.md" >}}) · [Data Firehose]({{< relref "resources/data-firehose.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/kinesis.md) — 공식 지원표 23번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `PutRecord` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/kinesis/put-record.html)
- [실제 기록 · 실습 21 · 작업자가 재시작되면 사진 이벤트를 어디서부터 읽을까?]({{< relref "lab-21-stream-checkpoint.md" >}})
