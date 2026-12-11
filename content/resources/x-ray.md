---
title: "X-Ray"
linkTitle: "관측·복구 · 공식표 042"
description: "요청 하나가 여러 서비스를 거칠 때 어느 구간에서 지연이나 오류가 생겼는지 추적합니다."
role: "observe"
api: "GetTraceSummaries"
keywordsText: "관측·복구 주문 API에서 X-Ray SDK로 완료된 처리 구간 하나를 보냅니다. 구간 이름은 orders로 두고 추적 ID와 시작·종료 시각을 기록해 둡니다. GetTraceSummaries에 방금 기록한 시각 전후 1분을 StartTime과 EndTime으로 넣고 FilterExpression을 service(\"orders\")로 지정합니다. TraceSummaries에서 Id를 원래 추적 ID와 맞추고 Duration으로 요청에 걸린 시간을 봅니다. 주문 API가 CloudWatch Logs에도 같은 추적 ID를 남기면 오래 걸린 요청의 로그만 골라 볼 수 있습니다. 로컬 Lambda와 API Gateway는 구간을 자동으로 보내지 않으므로 호출 측에서 기록한 부분만 보입니다. "
weight: 42
url: /resources/x-ray.html
---

## 최소 구성 {#setup}

주문 API에서 X-Ray SDK로 완료된 처리 구간 하나를 보냅니다. 구간 이름은 orders로 두고 추적 ID와 시작·종료 시각을 기록해 둡니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetTraceSummaries`에 방금 기록한 시각 전후 1분을 StartTime과 EndTime으로 넣고 FilterExpression을 service("orders")로 지정합니다. TraceSummaries에서 Id를 원래 추적 ID와 맞추고 Duration으로 요청에 걸린 시간을 봅니다.

## 응용과 연계 {#apply}

주문 API가 CloudWatch Logs에도 같은 추적 ID를 남기면 오래 걸린 요청의 로그만 골라 볼 수 있습니다. 로컬 Lambda와 API Gateway는 구간을 자동으로 보내지 않으므로 호출 측에서 기록한 부분만 보입니다.

함께 읽기: [CloudWatch Logs]({{< relref "resources/cloudwatch-logs.md" >}}) · [Lambda]({{< relref "resources/lambda.md" >}}) · [CloudWatch RUM]({{< relref "resources/cloudwatch-rum.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/xray.md) — 공식 지원표 42번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetTraceSummaries` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/xray/get-trace-summaries.html)
