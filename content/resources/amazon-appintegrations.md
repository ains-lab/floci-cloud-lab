---
title: "Amazon AppIntegrations"
linkTitle: "조정 · 공식표 056"
description: "외부 시스템의 이벤트를 받을 때 어느 버스에서 어떤 출처의 이벤트를 받아야 하는지 한 곳에 등록합니다."
role: "coordinate"
api: "GetEventIntegration"
keywordsText: "조정 이벤트 통합 ticket-feed를 만들 때 EventBridgeBus는 helpdesk, EventFilter.Source는 aws.partner/example.com/1234로 정합니다. GetEventIntegration에 Name=ticket-feed를 넣고 EventBridgeBus와 EventFilter.Source를 읽습니다. 두 값은 이벤트가 이미 도착했다는 표시가 아니라 수신할 버스와 출처에 대한 설정입니다. Amazon Connect 상담 화면에 티켓 알림을 붙이기 전에 EventBridge의 버스 이름과 발행 이벤트의 source를 이 설정과 대조합니다. Floci는 Connect 클라이언트를 이 통합에 연결하지 않으므로 화면 수신까지 시험할 수는 없습니다. "
weight: 56
url: /resources/amazon-appintegrations.html
---

## 최소 구성 {#setup}

이벤트 통합 ticket-feed를 만들 때 EventBridgeBus는 helpdesk, EventFilter.Source는 aws.partner/example.com/1234로 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetEventIntegration`에 Name=ticket-feed를 넣고 EventBridgeBus와 EventFilter.Source를 읽습니다. 두 값은 이벤트가 이미 도착했다는 표시가 아니라 수신할 버스와 출처에 대한 설정입니다.

## 응용과 연계 {#apply}

Amazon Connect 상담 화면에 티켓 알림을 붙이기 전에 EventBridge의 버스 이름과 발행 이벤트의 source를 이 설정과 대조합니다. Floci는 Connect 클라이언트를 이 통합에 연결하지 않으므로 화면 수신까지 시험할 수는 없습니다.

함께 읽기: [Amazon Connect]({{< relref "resources/amazon-connect.md" >}}) · [EventBridge]({{< relref "resources/eventbridge.md" >}}) · [Step Functions]({{< relref "resources/step-functions.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/appintegrations.md) — 공식 지원표 56번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetEventIntegration` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/appintegrations/get-event-integration.html)
