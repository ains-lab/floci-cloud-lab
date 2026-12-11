---
title: "EventBridge V2"
linkTitle: "조정 · 공식표 034"
description: "이벤트 버스의 구독자마다 다른 조건과 형식으로 이벤트를 보내고 싶을 때 쓰는 v2 인터페이스입니다."
role: "coordinate"
api: "DescribeSubscriber"
keywordsText: "조정 v2 이벤트 버스와 구독자, 필터, 전달 대상을 정합니다. v1 규칙과 다른 자원 유형입니다. DescribeSubscriber에 구독자 식별 정보를 주고 응답에서 대상, 필터와 상태를 확인합니다. 필터에 맞는 입력과 맞지 않는 입력을 구분합니다. 소비 앱이 주문 번호만 받도록 변환을 두면 원본 전체를 넘길 필요가 없습니다. 버스의 입력과 소비자의 수신 형식을 대조합니다. "
weight: 34
url: /resources/eventbridge-v2.html
---

## 최소 구성 {#setup}

v2 이벤트 버스와 구독자, 필터, 전달 대상을 정합니다. v1 규칙과 다른 자원 유형입니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeSubscriber`에 구독자 식별 정보를 주고 응답에서 대상, 필터와 상태를 확인합니다. 필터에 맞는 입력과 맞지 않는 입력을 구분합니다.

## 응용과 연계 {#apply}

소비 앱이 주문 번호만 받도록 변환을 두면 원본 전체를 넘길 필요가 없습니다. 버스의 입력과 소비자의 수신 형식을 대조합니다.

함께 읽기: [EventBridge]({{< relref "resources/eventbridge.md" >}}) · [EventBridge Scheduler]({{< relref "resources/eventbridge-scheduler.md" >}}) · [EventBridge Pipes]({{< relref "resources/eventbridge-pipes.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/eventbridgev2.md) — 공식 지원표 34번. 구성 설명과 예시는 실행 기록이 아닙니다.
