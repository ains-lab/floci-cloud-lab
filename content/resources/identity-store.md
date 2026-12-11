---
title: "Identity Store"
linkTitle: "신원·권한 · 공식표 049"
description: "이름이 비슷한 팀을 구분해 계정 권한을 할당할 때 디렉터리에서 그룹 ID와 표시 이름을 대조합니다."
role: "protect"
api: "DescribeGroup"
keywordsText: "신원·권한 IAM Identity Center 인스턴스의 IdentityStoreId와 그 저장소에 만든 그룹 AuditTeam의 GroupId를 준비합니다. DescribeGroup에 IdentityStoreId와 AuditTeam 생성 때 받은 GroupId를 넣습니다. DisplayName이 AuditTeam인지 봅니다. 그룹 이름을 읽은 것만으로 누가 소속됐는지는 알 수 없습니다. SSO Admin에서 감사팀에 계정을 할당할 때 표시 이름 대신 확인한 GroupId를 PrincipalId로 넘기고 PrincipalType은 GROUP으로 지정합니다. "
weight: 49
url: /resources/identity-store.html
---

## 최소 구성 {#setup}

IAM Identity Center 인스턴스의 IdentityStoreId와 그 저장소에 만든 그룹 AuditTeam의 GroupId를 준비합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeGroup`에 IdentityStoreId와 AuditTeam 생성 때 받은 GroupId를 넣습니다. DisplayName이 AuditTeam인지 봅니다. 그룹 이름을 읽은 것만으로 누가 소속됐는지는 알 수 없습니다.

## 응용과 연계 {#apply}

SSO Admin에서 감사팀에 계정을 할당할 때 표시 이름 대신 확인한 GroupId를 PrincipalId로 넘기고 PrincipalType은 GROUP으로 지정합니다.

함께 읽기: [IAM Identity Center (SSO Admin)]({{< relref "resources/iam-identity-center-sso-admin.md" >}}) · [IAM Identity Center OIDC]({{< relref "resources/iam-identity-center-oidc.md" >}}) · [IAM Identity Center Access Portal]({{< relref "resources/iam-identity-center-access-portal.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/identitystore.md) — 공식 지원표 49번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeGroup` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/identitystore/describe-group.html)
