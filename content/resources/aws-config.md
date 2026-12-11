---
title: "AWS Config"
linkTitle: "관측·복구 · 공식표 133"
description: "자원 설정이 운영 기준에 맞는지 어떤 규칙이 언제 평가했는지 볼 때 씁니다."
role: "observe"
api: "DescribeConfigRuleEvaluationStatus"
keywordsText: "관측·복구 기록할 자원 유형과 점검 규칙을 정합니다. 평가 시각과 자원별 준수 판정은 다른 정보입니다. DescribeConfigRuleEvaluationStatus에 규칙 이름을 넣어 마지막 평가 시각과 오류를 확인합니다. 개별 판정은 GetComplianceDetailsByConfigRule에서 읽습니다. 공개 접근을 금지한 S3 버킷이 있다면 규칙의 평가 대상과 버킷 ID를 맞춥니다. 아직 평가되지 않은 버킷을 준수 상태로 세지 않습니다. "
weight: 133
url: /resources/aws-config.html
---

## 최소 구성 {#setup}

기록할 자원 유형과 점검 규칙을 정합니다. 평가 시각과 자원별 준수 판정은 다른 정보입니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeConfigRuleEvaluationStatus`에 규칙 이름을 넣어 마지막 평가 시각과 오류를 확인합니다. 개별 판정은 `GetComplianceDetailsByConfigRule`에서 읽습니다.

## 응용과 연계 {#apply}

공개 접근을 금지한 S3 버킷이 있다면 규칙의 평가 대상과 버킷 ID를 맞춥니다. 아직 평가되지 않은 버킷을 준수 상태로 세지 않습니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [CloudFormation]({{< relref "resources/cloudformation.md" >}}) · [Cloud Control API]({{< relref "resources/cloud-control-api.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/config.md) — 공식 지원표 133번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeConfigRuleEvaluationStatus` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/configservice/describe-config-rule-evaluation-status.html)
