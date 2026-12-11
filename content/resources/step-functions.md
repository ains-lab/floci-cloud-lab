---
title: "Step Functions"
linkTitle: "조정 · 공식표 029"
description: "여러 작업의 순서, 분기, 재시도를 코드 밖에서 한 흐름으로 관리할 때 씁니다."
role: "coordinate"
api: "DescribeStateMachine"
keywordsText: "조정 상태 머신 정의, 시작 상태, 호출할 대상과 실행 역할을 준비합니다. 정의와 개별 실행의 기록을 구분합니다. DescribeStateMachine에 상태 머신 ARN을 넣어 definition 안의 StartAt과 States를 확인합니다. 실제 분기 결과는 실행 이력을 봅니다. 검수 여부에 따라 필요한 사진만 SQS 작업 큐로 보냅니다. 상태 머신의 성공과 소비자가 실제 받은 작업 수를 따로 확인합니다. "
weight: 29
url: /resources/step-functions.html
---

## 최소 구성 {#setup}

상태 머신 정의, 시작 상태, 호출할 대상과 실행 역할을 준비합니다. 정의와 개별 실행의 기록을 구분합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeStateMachine`에 상태 머신 ARN을 넣어 `definition` 안의 `StartAt`과 `States`를 확인합니다. 실제 분기 결과는 실행 이력을 봅니다.

## 응용과 연계 {#apply}

검수 여부에 따라 필요한 사진만 SQS 작업 큐로 보냅니다. 상태 머신의 성공과 소비자가 실제 받은 작업 수를 따로 확인합니다.

함께 읽기: [SQS]({{< relref "resources/sqs.md" >}}) · [SWF]({{< relref "resources/swf.md" >}}) · [Amazon Connect]({{< relref "resources/amazon-connect.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/step-functions.md) — 공식 지원표 29번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeStateMachine` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/stepfunctions/describe-state-machine.html)
- [실제 기록 · 실습 14 · 검수가 필요한 사진만 작업 큐로 보내기]({{< relref "lab-14-review-workflow.md" >}})
- [실제 기록 · 실습 37 · 색인과 미리보기 결과가 모두 준비된 뒤 알림 한 건 보내기]({{< relref "lab-37-parallel-publish.md" >}})
