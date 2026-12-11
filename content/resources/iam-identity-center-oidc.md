---
title: "IAM Identity Center OIDC"
linkTitle: "신원·권한 · 공식표 047"
description: "사용자가 계정 포털에 로그인할 도구를 만들 때 먼저 그 도구를 로그인 서비스의 클라이언트로 등록합니다."
role: "protect"
api: "RegisterClient"
keywordsText: "신원·권한 로컬 OIDC 서비스를 사용할 공개 클라이언트 이름(예: handbook-reader)과 유형 public을 정합니다. 등록 자체에는 사용자나 계정 할당이 필요 없습니다. RegisterClient에 clientName=handbook-reader와 clientType=public을 넣습니다. 응답의 authorizationEndpoint는 사용자를 보낼 인증 주소이고 tokenEndpoint는 승인 후 도구가 사용할 주소입니다. 등록만으로 로그인한 것은 아닙니다. 데스크톱 앱의 로그인 화면이 로컬 인증 주소를 여는지 확인합니다. 이후 Access Portal에 계정을 표시하려면 로컬 OIDC 설정을 Identity Store의 특정 사용자 ID에 연결하고 그 사용자로 승인을 마쳐야 합니다. "
weight: 47
url: /resources/iam-identity-center-oidc.html
---

## 최소 구성 {#setup}

로컬 OIDC 서비스를 사용할 공개 클라이언트 이름(예: handbook-reader)과 유형 public을 정합니다. 등록 자체에는 사용자나 계정 할당이 필요 없습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`RegisterClient`에 clientName=handbook-reader와 clientType=public을 넣습니다. 응답의 authorizationEndpoint는 사용자를 보낼 인증 주소이고 tokenEndpoint는 승인 후 도구가 사용할 주소입니다. 등록만으로 로그인한 것은 아닙니다.

## 응용과 연계 {#apply}

데스크톱 앱의 로그인 화면이 로컬 인증 주소를 여는지 확인합니다. 이후 Access Portal에 계정을 표시하려면 로컬 OIDC 설정을 Identity Store의 특정 사용자 ID에 연결하고 그 사용자로 승인을 마쳐야 합니다.

함께 읽기: [Identity Store]({{< relref "resources/identity-store.md" >}}) · [IAM Identity Center (SSO Admin)]({{< relref "resources/iam-identity-center-sso-admin.md" >}}) · [IAM Identity Center Access Portal]({{< relref "resources/iam-identity-center-access-portal.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/ssooidc.md) — 공식 지원표 47번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `RegisterClient` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/sso-oidc/register-client.html)
