---
title: "API Gateway v1"
linkTitle: "연결 · 공식표 012"
description: "메서드·리소스·배포 단계를 세밀하게 관리하는 REST API가 필요할 때 씁니다."
role: "connect"
api: "GetRestApis"
keywordsText: "연결 REST API 안에 /photos 리소스와 GET 메서드, 통합 대상을 만들고 배포할 스테이지를 정합니다. GetRestApis로 목록의 id와 name을 찾습니다. API가 보이더라도 배포된 스테이지에서 경로를 호출해야 실제 응답을 확인할 수 있습니다. 외부 요청의 경로와 메서드를 내부 Lambda 핸들러에 연결합니다. 앱에서 보는 HTTP 응답과 함수의 로그를 함께 추적합니다. "
weight: 12
url: /resources/api-gateway-v1.html
---

## 최소 구성 {#setup}

REST API 안에 `/photos` 리소스와 `GET` 메서드, 통합 대상을 만들고 배포할 스테이지를 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetRestApis`로 목록의 `id`와 `name`을 찾습니다. API가 보이더라도 배포된 스테이지에서 경로를 호출해야 실제 응답을 확인할 수 있습니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws apigateway get-rest-apis --query "items[].name"
```

## 응용과 연계 {#apply}

외부 요청의 경로와 메서드를 내부 Lambda 핸들러에 연결합니다. 앱에서 보는 HTTP 응답과 함수의 로그를 함께 추적합니다.

함께 읽기: [Lambda]({{< relref "resources/lambda.md" >}}) · [API Gateway v2]({{< relref "resources/api-gateway-v2.md" >}}) · [Amazon Verified Permissions]({{< relref "resources/amazon-verified-permissions.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/api-gateway.md) — 공식 지원표 12번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetRestApis` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/apigateway/get-rest-apis.html)
- [실제 기록 · 실습 7 · GET /photos를 호출해 모의 응답 확인하기]({{< relref "lab-07-api-gateway.md" >}})
