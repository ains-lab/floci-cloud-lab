---
title: "SWF"
linkTitle: "조정 · 공식표 030"
description: "기존 SWF 워크플로에서 어떤 버전의 작업 절차를 사용 중인지 확인할 때 씁니다."
role: "coordinate"
api: "DescribeWorkflowType"
keywordsText: "조정 도메인, 버전이 있는 워크플로 유형, 결정을 내릴 워커와 활동을 수행할 워커를 구분합니다. DescribeWorkflowType에 도메인과 유형 이름·버전을 넣어 typeInfo.status와 기본 작업 목록을 읽습니다. 주문 처리 워커가 폴링하는 목록과 워크플로 유형의 기본 목록을 대조합니다. 유형 등록만으로 워커가 작업을 수행하지는 않습니다. "
weight: 30
url: /resources/swf.html
---

## 최소 구성 {#setup}

도메인, 버전이 있는 워크플로 유형, 결정을 내릴 워커와 활동을 수행할 워커를 구분합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeWorkflowType`에 도메인과 유형 이름·버전을 넣어 `typeInfo.status`와 기본 작업 목록을 읽습니다.

## 응용과 연계 {#apply}

주문 처리 워커가 폴링하는 목록과 워크플로 유형의 기본 목록을 대조합니다. 유형 등록만으로 워커가 작업을 수행하지는 않습니다.

함께 읽기: [Step Functions]({{< relref "resources/step-functions.md" >}}) · [SQS]({{< relref "resources/sqs.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/swf.md) — 공식 지원표 30번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeWorkflowType` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/swf/describe-workflow-type.html)
