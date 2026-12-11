---
title: "EventBridge Scheduler"
linkTitle: "조정 · 공식표 035"
description: "특정 시각이나 반복 일정에 작업을 시작해야 할 때 씁니다."
role: "coordinate"
api: "GetSchedule"
keywordsText: "조정 일정 그룹과 이름, 시간 표현식, 시간대, 호출 대상과 실행 역할을 정합니다. GetSchedule에 그룹과 이름을 넣어 ScheduleExpression, ScheduleExpressionTimezone, Target.Arn을 읽습니다. 일정 설정은 실행 이력이 아닙니다. 매일 마감 작업을 SQS에 넣을 때 운영 시간대와 큐 ARN을 지정합니다. 소비자 쪽에서 해당 영업일 작업을 한 번만 반영하도록 합니다. "
weight: 35
url: /resources/eventbridge-scheduler.html
---

## 최소 구성 {#setup}

일정 그룹과 이름, 시간 표현식, 시간대, 호출 대상과 실행 역할을 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetSchedule`에 그룹과 이름을 넣어 `ScheduleExpression`, `ScheduleExpressionTimezone`, `Target.Arn`을 읽습니다. 일정 설정은 실행 이력이 아닙니다.

## 응용과 연계 {#apply}

매일 마감 작업을 SQS에 넣을 때 운영 시간대와 큐 ARN을 지정합니다. 소비자 쪽에서 해당 영업일 작업을 한 번만 반영하도록 합니다.

함께 읽기: [SQS]({{< relref "resources/sqs.md" >}}) · [EventBridge]({{< relref "resources/eventbridge.md" >}}) · [EventBridge V2]({{< relref "resources/eventbridge-v2.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/scheduler.md) — 공식 지원표 35번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetSchedule` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/scheduler/get-schedule.html)
