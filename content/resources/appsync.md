---
title: "AppSync"
linkTitle: "연결 · 공식표 096"
description: "앱이 화면에 필요한 여러 필드를 GraphQL 요청 한 번으로 받아야 할 때 씁니다."
role: "connect"
api: "GetGraphqlApi"
keywordsText: "연결 GraphQL API, 스키마, 데이터를 가져올 원본과 필드별 리졸버를 준비합니다. GetGraphqlApi에 API ID를 주고 graphqlApi.uris와 인증 방식을 확인합니다. 주소가 있다고 모든 필드의 조회가 성공하는 것은 아닙니다. 상품 필드는 DynamoDB에서, 계산한 배송 예정일은 Lambda에서 가져올 수 있습니다. 각 리졸버가 같은 주문 ID를 받는지 확인합니다. "
weight: 96
url: /resources/appsync.html
---

## 최소 구성 {#setup}

GraphQL API, 스키마, 데이터를 가져올 원본과 필드별 리졸버를 준비합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetGraphqlApi`에 API ID를 주고 `graphqlApi.uris`와 인증 방식을 확인합니다. 주소가 있다고 모든 필드의 조회가 성공하는 것은 아닙니다.

## 응용과 연계 {#apply}

상품 필드는 DynamoDB에서, 계산한 배송 예정일은 Lambda에서 가져올 수 있습니다. 각 리졸버가 같은 주문 ID를 받는지 확인합니다.

함께 읽기: [DynamoDB]({{< relref "resources/dynamodb.md" >}}) · [Lambda]({{< relref "resources/lambda.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/appsync.md) — 공식 지원표 96번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetGraphqlApi` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/appsync/get-graphql-api.html)
