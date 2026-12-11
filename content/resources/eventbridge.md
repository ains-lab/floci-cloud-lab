---
title: "EventBridge"
linkTitle: "조정 · 공식표 033"
description: "여러 앱에서 온 이벤트 중 조건에 맞는 것만 골라 전달할 때 씁니다."
role: "coordinate"
api: "DescribeRule"
keywordsText: "조정 이벤트 버스와 규칙, 대상 큐나 함수, 대상을 호출할 권한을 준비합니다. DescribeRule에 버스와 규칙 이름을 넣어 EventPattern과 State를 읽습니다. 전달 대상은 ListTargetsByRule에서 별도로 봅니다. 사진 이벤트만 SQS로 보낼 때 사진·문서 이벤트를 한 건씩 대조합니다. 규칙이 존재하는지와 어떤 메시지가 큐에 도착했는지 나누어 확인합니다. "
weight: 33
url: /resources/eventbridge.html
---

## 최소 구성 {#setup}

이벤트 버스와 규칙, 대상 큐나 함수, 대상을 호출할 권한을 준비합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeRule`에 버스와 규칙 이름을 넣어 `EventPattern`과 `State`를 읽습니다. 전달 대상은 `ListTargetsByRule`에서 별도로 봅니다.

## 응용과 연계 {#apply}

사진 이벤트만 SQS로 보낼 때 사진·문서 이벤트를 한 건씩 대조합니다. 규칙이 존재하는지와 어떤 메시지가 큐에 도착했는지 나누어 확인합니다.

함께 읽기: [SQS]({{< relref "resources/sqs.md" >}}) · [EventBridge V2]({{< relref "resources/eventbridge-v2.md" >}}) · [EventBridge Scheduler]({{< relref "resources/eventbridge-scheduler.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/eventbridge.md) — 공식 지원표 33번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeRule` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/events/describe-rule.html)
- [실제 기록 · 실습 6 · 사진 이벤트만 골라 큐에 보내기]({{< relref "lab-06-eventbridge.md" >}})
- [실제 기록 · 실습 36 · 이벤트 원본을 바꾸지 않고 작업 큐의 스키마 바꾸기]({{< relref "lab-36-event-schema-adapter.md" >}})
