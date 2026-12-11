---
title: "Application Auto Scaling"
linkTitle: "실행 · 공식표 106"
description: "EC2 대수가 아닌 ECS 작업 수나 데이터베이스 처리량 같은 서비스별 용량을 자동 조절합니다."
role: "run"
api: "DescribeScalableTargets"
keywordsText: "실행 서비스 네임스페이스, 자원 ID, 조정할 항목, 최소·최대 용량을 지정합니다. 자동 조절에는 정책도 필요합니다. DescribeScalableTargets에 서비스 네임스페이스를 넣어 ScalableTargets의 자원 ID와 조정 항목을 봅니다. 등록된 상한이 실제 용량은 아닙니다. ECS 서비스의 희망 작업 수를 조정하도록 등록한 뒤, 정책의 지표와 ECS에서 실행 중인 작업 수를 각각 확인합니다. "
weight: 106
url: /resources/application-auto-scaling.html
---

## 최소 구성 {#setup}

서비스 네임스페이스, 자원 ID, 조정할 항목, 최소·최대 용량을 지정합니다. 자동 조절에는 정책도 필요합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeScalableTargets`에 서비스 네임스페이스를 넣어 `ScalableTargets`의 자원 ID와 조정 항목을 봅니다. 등록된 상한이 실제 용량은 아닙니다.

## 응용과 연계 {#apply}

ECS 서비스의 희망 작업 수를 조정하도록 등록한 뒤, 정책의 지표와 ECS에서 실행 중인 작업 수를 각각 확인합니다.

함께 읽기: [ECS]({{< relref "resources/ecs.md" >}}) · [DynamoDB]({{< relref "resources/dynamodb.md" >}}) · [Service Quotas]({{< relref "resources/service-quotas.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/applicationautoscaling.md) — 공식 지원표 106번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeScalableTargets` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/application-autoscaling/describe-scalable-targets.html)
