---
title: "Security Hub"
linkTitle: "신원·권한 · 공식표 053"
description: "여러 보안 도구의 경고를 한곳에서 검토하려 할 때 해당 계정과 리전에 보안 허브가 켜져 있는지 먼저 봅니다."
role: "protect"
api: "DescribeHub"
keywordsText: "신원·권한 실습 계정의 한 리전에서 EnableSecurityHub로 허브를 켭니다. 허브 자체를 조회하는 데 검사 결과나 회원 계정은 필요 없습니다. DescribeHub를 허브를 켠 리전에서 별도 입력 필드 없이 호출합니다. HubArn에 들어 있는 계정과 리전이 점검 대상과 일치하는지 봅니다. 이는 경고 건수가 아니라 허브의 식별자입니다. 보안 점검 앱에서 테스트 경고를 BatchImportFindings로 넣고 같은 리전의 GetFindings에서 경고 ID를 대조합니다. 로컬에서 가져온 경고를 읽는 것과 보안 기준을 실제로 검사하는 것은 별개입니다. "
weight: 53
url: /resources/security-hub.html
---

## 최소 구성 {#setup}

실습 계정의 한 리전에서 `EnableSecurityHub`로 허브를 켭니다. 허브 자체를 조회하는 데 검사 결과나 회원 계정은 필요 없습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeHub`를 허브를 켠 리전에서 별도 입력 필드 없이 호출합니다. HubArn에 들어 있는 계정과 리전이 점검 대상과 일치하는지 봅니다. 이는 경고 건수가 아니라 허브의 식별자입니다.

## 응용과 연계 {#apply}

보안 점검 앱에서 테스트 경고를 `BatchImportFindings`로 넣고 같은 리전의 `GetFindings`에서 경고 ID를 대조합니다. 로컬에서 가져온 경고를 읽는 것과 보안 기준을 실제로 검사하는 것은 별개입니다.

함께 읽기: [GuardDuty]({{< relref "resources/guardduty.md" >}}) · [Amazon Detective]({{< relref "resources/amazon-detective.md" >}}) · [Amazon Macie]({{< relref "resources/amazon-macie.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/securityhub.md) — 공식 지원표 53번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeHub` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/securityhub/describe-hub.html)
