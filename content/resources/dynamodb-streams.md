---
title: "DynamoDB Streams"
linkTitle: "조정 · 공식표 008"
description: "테이블을 반복해서 훑지 않고 어떤 항목이 바뀌었는지 순서대로 읽을 때 씁니다."
role: "coordinate"
api: "GetRecords"
keywordsText: "조정 DynamoDB 테이블에서 스트림과 필요한 이미지 유형을 켭니다. 스트림 ARN, 샤드 ID, 샤드 이터레이터를 차례로 얻습니다. GetRecords에 이터레이터를 넣고 Records의 변경 종류와 dynamodb.Keys를 봅니다. 다음 읽기에는 응답의 NextShardIterator를 씁니다. 소비자가 변경된 키만 검색 색인에 반영합니다. 재시작 때 같은 변경을 처리할 수 있으므로 이벤트 ID로 중복 반영을 구분합니다. "
weight: 8
url: /resources/dynamodb-streams.html
---

## 최소 구성 {#setup}

DynamoDB 테이블에서 스트림과 필요한 이미지 유형을 켭니다. 스트림 ARN, 샤드 ID, 샤드 이터레이터를 차례로 얻습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetRecords`에 이터레이터를 넣고 `Records`의 변경 종류와 `dynamodb.Keys`를 봅니다. 다음 읽기에는 응답의 `NextShardIterator`를 씁니다.

## 응용과 연계 {#apply}

소비자가 변경된 키만 검색 색인에 반영합니다. 재시작 때 같은 변경을 처리할 수 있으므로 이벤트 ID로 중복 반영을 구분합니다.

함께 읽기: [DynamoDB]({{< relref "resources/dynamodb.md" >}}) · [Lambda]({{< relref "resources/lambda.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/dynamodb.md?plain=1#L164) — 공식 지원표 8번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetRecords` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/dynamodbstreams/get-records.html)
