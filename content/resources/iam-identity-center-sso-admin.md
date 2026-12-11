---
title: "IAM Identity Center (SSO Admin)"
linkTitle: "신원·권한 · 공식표 046"
description: "여러 계정의 직원에게 같은 접근 권한을 줄 때 권한과 로그인 유지 시간을 하나의 권한 집합으로 관리합니다."
role: "protect"
api: "DescribePermissionSet"
keywordsText: "신원·권한 IAM Identity Center 인스턴스 하나와 그 안에 만든 권한 집합 AuditView 하나를 준비합니다. 세션 시간은 PT1H(1시간)로 설정하고 두 리소스의 ARN을 기록합니다. DescribePermissionSet에 해당 InstanceArn과 AuditView의 PermissionSetArn을 넣습니다. PermissionSet.Name과 SessionDuration을 읽으면 어떤 권한 집합을 골랐고 세션이 얼마나 유지되는지 알 수 있습니다. SSO Admin에서 감사팀에 계정을 할당할 때 이 권한 집합 ARN, 대상 계정 ID, Identity Store 그룹 ID를 함께 사용합니다. 권한 집합을 수정했다면 대상 계정에 다시 반영해야 기존 역할도 바뀝니다. "
weight: 46
url: /resources/iam-identity-center-sso-admin.html
---

## 최소 구성 {#setup}

IAM Identity Center 인스턴스 하나와 그 안에 만든 권한 집합 AuditView 하나를 준비합니다. 세션 시간은 PT1H(1시간)로 설정하고 두 리소스의 ARN을 기록합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribePermissionSet`에 해당 InstanceArn과 AuditView의 PermissionSetArn을 넣습니다. PermissionSet.Name과 SessionDuration을 읽으면 어떤 권한 집합을 골랐고 세션이 얼마나 유지되는지 알 수 있습니다.

## 응용과 연계 {#apply}

SSO Admin에서 감사팀에 계정을 할당할 때 이 권한 집합 ARN, 대상 계정 ID, Identity Store 그룹 ID를 함께 사용합니다. 권한 집합을 수정했다면 대상 계정에 다시 반영해야 기존 역할도 바뀝니다.

함께 읽기: [Identity Store]({{< relref "resources/identity-store.md" >}}) · [IAM Identity Center OIDC]({{< relref "resources/iam-identity-center-oidc.md" >}}) · [IAM Identity Center Access Portal]({{< relref "resources/iam-identity-center-access-portal.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/ssoadmin.md) — 공식 지원표 46번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribePermissionSet` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/sso-admin/describe-permission-set.html)
