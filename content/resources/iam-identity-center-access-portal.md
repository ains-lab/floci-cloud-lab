---
title: "IAM Identity Center Access Portal"
linkTitle: "신원·권한 · 공식표 048"
description: "직원이 로그인한 뒤 특정 계정에서 고를 수 있는 역할만 화면에 표시할 때 씁니다."
role: "protect"
api: "ListAccountRoles"
keywordsText: "신원·권한 Identity Store 사용자에게 SSO Admin에서 실습 계정의 AuditView 권한 집합을 할당합니다. 해당 사용자와 연결된 로컬 OIDC 로그인 세션 하나가 필요합니다. ListAccountRoles를 로그인한 사용자의 세션에서 호출합니다. accountId에는 할당한 12자리 계정 ID를 넣고 roleList의 roleName에서 AuditView를 찾습니다. 이는 계정의 모든 IAM 역할이 아니라 이 사용자에게 할당된 이름입니다. 계정 선택 화면에서 사용자가 고른 계정 ID로 역할 목록을 새로 읽고, 역할 선택 화면에는 그 응답의 roleName만 표시합니다. Identity Store 그룹을 통한 할당도 목록에 포함될 수 있습니다. "
weight: 48
url: /resources/iam-identity-center-access-portal.html
---

## 최소 구성 {#setup}

Identity Store 사용자에게 SSO Admin에서 실습 계정의 AuditView 권한 집합을 할당합니다. 해당 사용자와 연결된 로컬 OIDC 로그인 세션 하나가 필요합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListAccountRoles`를 로그인한 사용자의 세션에서 호출합니다. accountId에는 할당한 12자리 계정 ID를 넣고 roleList의 roleName에서 AuditView를 찾습니다. 이는 계정의 모든 IAM 역할이 아니라 이 사용자에게 할당된 이름입니다.

## 응용과 연계 {#apply}

계정 선택 화면에서 사용자가 고른 계정 ID로 역할 목록을 새로 읽고, 역할 선택 화면에는 그 응답의 roleName만 표시합니다. Identity Store 그룹을 통한 할당도 목록에 포함될 수 있습니다.

함께 읽기: [Identity Store]({{< relref "resources/identity-store.md" >}}) · [IAM Identity Center (SSO Admin)]({{< relref "resources/iam-identity-center-sso-admin.md" >}}) · [IAM Identity Center OIDC]({{< relref "resources/iam-identity-center-oidc.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/ssoportal.md) — 공식 지원표 48번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `ListAccountRoles` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/sso/list-account-roles.html)
