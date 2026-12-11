---
title: "CloudWatch RUM"
linkTitle: "관측·복구 · 공식표 041"
description: "방문자가 어느 웹사이트에서 겪은 오류를 모을지 정할 때 사이트 도메인과 수집 설정을 앱 모니터에 등록합니다."
role: "observe"
api: "GetAppMonitor"
keywordsText: "관측·복구 같은 계정과 리전에 이름이 shop-web이고 도메인이 shop.example.com인 앱 모니터 하나를 만듭니다. GetAppMonitor에 Name=shop-web을 넣고 AppMonitor의 Domain을 읽습니다. 여기에 나온 도메인이 관측 대상으로 등록한 사이트입니다. 상점 웹앱의 RUM 클라이언트에 넣을 모니터 ID와 도메인을 이 설정과 맞춥니다. Floci는 설정만 보관하며 브라우저 이벤트를 받거나 CloudWatch Logs로 복사하지 않습니다. "
weight: 41
url: /resources/cloudwatch-rum.html
---

## 최소 구성 {#setup}

같은 계정과 리전에 이름이 shop-web이고 도메인이 shop.example.com인 앱 모니터 하나를 만듭니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetAppMonitor`에 Name=shop-web을 넣고 AppMonitor의 Domain을 읽습니다. 여기에 나온 도메인이 관측 대상으로 등록한 사이트입니다.

## 응용과 연계 {#apply}

상점 웹앱의 RUM 클라이언트에 넣을 모니터 ID와 도메인을 이 설정과 맞춥니다. Floci는 설정만 보관하며 브라우저 이벤트를 받거나 CloudWatch Logs로 복사하지 않습니다.

함께 읽기: [CloudWatch Logs]({{< relref "resources/cloudwatch-logs.md" >}}) · [X-Ray]({{< relref "resources/x-ray.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/rum.md) — 공식 지원표 41번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetAppMonitor` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/rum/get-app-monitor.html)
