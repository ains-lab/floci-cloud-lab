---
title: "API Gateway v2"
linkTitle: "연결 · 공식표 013"
description: "HTTP API나 WebSocket API에서 요청을 경로별 처리기로 연결할 때 씁니다."
role: "connect"
api: "GetRoutes"
keywordsText: "연결 HTTP API, 백엔드 통합, GET /photos 같은 라우트 키와 스테이지를 정합니다. GetRoutes에 API ID를 넣고 Items의 RouteKey와 Target을 봅니다. 기본 경로와 구체적인 경로가 어디로 연결되는지 비교합니다. Lambda 함수와 HTTP 통합의 ID를 대조하면 새 경로가 어느 처리기로 가는지 알 수 있습니다. 실제 요청의 응답은 별도로 호출해 확인합니다. "
weight: 13
url: /resources/api-gateway-v2.html
---

## 최소 구성 {#setup}

HTTP API, 백엔드 통합, `GET /photos` 같은 라우트 키와 스테이지를 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetRoutes`에 API ID를 넣고 `Items`의 `RouteKey`와 `Target`을 봅니다. 기본 경로와 구체적인 경로가 어디로 연결되는지 비교합니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws apigatewayv2 get-apis --query "Items[].Name"
```

## 응용과 연계 {#apply}

Lambda 함수와 HTTP 통합의 ID를 대조하면 새 경로가 어느 처리기로 가는지 알 수 있습니다. 실제 요청의 응답은 별도로 호출해 확인합니다.

함께 읽기: [Lambda]({{< relref "resources/lambda.md" >}}) · [API Gateway v1]({{< relref "resources/api-gateway-v1.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/api-gateway.md?plain=1#L905) — 공식 지원표 13번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetRoutes` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/apigatewayv2/get-routes.html)
