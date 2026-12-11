---
title: "EventBridge Pipes"
linkTitle: "조정 · 공식표 036"
description: "이벤트 원본 하나를 대상 하나에 연결하면서 필터나 변환을 중간에 적용할 때 씁니다."
role: "coordinate"
api: "DescribePipe"
keywordsText: "조정 원본, 대상, 파이프 이름과 실행 역할이 필요합니다. 특정 메시지만 통과시키려면 필터를 추가합니다. DescribePipe에 이름을 넣어 Source, Target, CurrentState를 확인합니다. 실행 중이라는 상태와 메시지 전달 성공을 구분합니다. SQS 원본의 주문 메시지를 Step Functions 입력으로 전달합니다. 생산자의 주문 ID가 변환 뒤에도 상태 머신 입력에 남는지 확인합니다. "
weight: 36
url: /resources/eventbridge-pipes.html
---

## 최소 구성 {#setup}

원본, 대상, 파이프 이름과 실행 역할이 필요합니다. 특정 메시지만 통과시키려면 필터를 추가합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribePipe`에 이름을 넣어 `Source`, `Target`, `CurrentState`를 확인합니다. 실행 중이라는 상태와 메시지 전달 성공을 구분합니다.

## 응용과 연계 {#apply}

SQS 원본의 주문 메시지를 Step Functions 입력으로 전달합니다. 생산자의 주문 ID가 변환 뒤에도 상태 머신 입력에 남는지 확인합니다.

함께 읽기: [Step Functions]({{< relref "resources/step-functions.md" >}}) · [SQS]({{< relref "resources/sqs.md" >}}) · [EventBridge]({{< relref "resources/eventbridge.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/pipes.md) — 공식 지원표 36번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribePipe` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/pipes/describe-pipe.html)
