---
title: "DynamoDB"
linkTitle: "데이터 · 공식표 007"
description: "주문 번호처럼 정해진 키로 짧은 업무 기록을 저장하고 빠르게 찾을 때 씁니다."
role: "data"
api: "PutItem · GetItem"
keywordsText: "데이터 테이블 이름과 파티션 키 id를 정합니다. 같은 파티션에서 여러 항목을 구분해야 한다면 정렬 키를 추가합니다. PutItem에 id=order-01과 상태를 넣고 GetItem에 전체 기본 키를 전달해 Item을 읽습니다. 없는 항목은 Item이 없습니다. SQS 작업자가 주문 상태를 갱신합니다. 중복 메시지라면 조건부 쓰기로 이미 처리한 주문의 결과를 덮어쓰지 않게 합니다. "
weight: 7
url: /resources/dynamodb.html
---

## 최소 구성 {#setup}

테이블 이름과 파티션 키 `id`를 정합니다. 같은 파티션에서 여러 항목을 구분해야 한다면 정렬 키를 추가합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`PutItem`에 `id=order-01`과 상태를 넣고 `GetItem`에 전체 기본 키를 전달해 `Item`을 읽습니다. 없는 항목은 `Item`이 없습니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws dynamodb get-item --table-name demo-orders --key '{"id":{"S":"order-01"}}' --consistent-read
```

## 응용과 연계 {#apply}

SQS 작업자가 주문 상태를 갱신합니다. 중복 메시지라면 조건부 쓰기로 이미 처리한 주문의 결과를 덮어쓰지 않게 합니다.

함께 읽기: [SQS]({{< relref "resources/sqs.md" >}}) · [S3 Vectors]({{< relref "resources/s3-vectors.md" >}}) · [S3]({{< relref "resources/s3.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/dynamodb.md) — 공식 지원표 7번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `PutItem` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/dynamodb/put-item.html)
- [실제 기록 · 실습 4 · DynamoDB에 사진 처리 상태 기록하기]({{< relref "lab-04-dynamodb.md" >}})
- [실제 기록 · 실습 61 · 같은 주문 세 건을 Query와 Scan으로 읽기]({{< relref "lab-61-query-vs-scan.md" >}})
