---
title: "S3 Vectors"
linkTitle: "데이터 · 공식표 005"
description: "문장이 달라도 의미가 비슷한 문서를 벡터 거리로 찾을 때 씁니다."
role: "data"
api: "QueryVectors"
keywordsText: "데이터 벡터 버킷과 인덱스를 만들고 벡터 차원과 거리 기준을 정합니다. 문서 조각마다 고유 키와 같은 차원의 벡터를 넣습니다. QueryVectors에 인덱스, 질의 벡터, topK를 넣고 가까운 결과의 key를 봅니다. 거리 반환을 요청하면 결과 간 거리도 비교할 수 있습니다. S3 원문 키와 벡터 키의 대응을 저장합니다. 원문 삭제 알림을 받은 작업자가 해당 조각의 벡터도 지워 검색 결과에 남지 않게 합니다. "
weight: 5
url: /resources/s3-vectors.html
---

## 최소 구성 {#setup}

벡터 버킷과 인덱스를 만들고 벡터 차원과 거리 기준을 정합니다. 문서 조각마다 고유 키와 같은 차원의 벡터를 넣습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`QueryVectors`에 인덱스, 질의 벡터, `topK`를 넣고 가까운 결과의 `key`를 봅니다. 거리 반환을 요청하면 결과 간 거리도 비교할 수 있습니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws s3vectors list-vector-buckets
```

## 응용과 연계 {#apply}

S3 원문 키와 벡터 키의 대응을 저장합니다. 원문 삭제 알림을 받은 작업자가 해당 조각의 벡터도 지워 검색 결과에 남지 않게 합니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [DynamoDB]({{< relref "resources/dynamodb.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/s3vectors.md) — 공식 지원표 5번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `QueryVectors` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/s3vectors/query-vectors.html)
- [실제 기록 · 실습 57 · 삭제한 문서가 벡터 검색에 남지 않게 하기]({{< relref "lab-57-vector-delete.md" >}})
