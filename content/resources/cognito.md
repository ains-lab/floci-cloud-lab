---
title: "Cognito"
linkTitle: "신원·권한 · 공식표 018"
description: "앱 사용자의 가입·로그인과 토큰 발급을 한곳에서 다룰 때 씁니다."
role: "protect"
api: "ListUserPools"
keywordsText: "신원·권한 사용자 풀과 앱 클라이언트를 정합니다. 사용자 디렉터리와 AWS 임시 권한을 주는 자격 증명 풀은 서로 다릅니다. ListUserPools에 최대 결과 수를 넣고 UserPools에서 이름과 ID를 찾습니다. 사용자가 실제로 인증됐는지는 로그인 결과를 확인합니다. API Gateway가 사용자 풀 토큰을 받으면 발급자와 대상 클라이언트를 검증한 뒤 앱 요청을 전달하도록 구성할 수 있습니다. "
weight: 18
url: /resources/cognito.html
---

## 최소 구성 {#setup}

사용자 풀과 앱 클라이언트를 정합니다. 사용자 디렉터리와 AWS 임시 권한을 주는 자격 증명 풀은 서로 다릅니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListUserPools`에 최대 결과 수를 넣고 `UserPools`에서 이름과 ID를 찾습니다. 사용자가 실제로 인증됐는지는 로그인 결과를 확인합니다.

## 응용과 연계 {#apply}

API Gateway가 사용자 풀 토큰을 받으면 발급자와 대상 클라이언트를 검증한 뒤 앱 요청을 전달하도록 구성할 수 있습니다.

함께 읽기: [Cognito Identity]({{< relref "resources/cognito-identity.md" >}}) · [STS]({{< relref "resources/sts.md" >}}) · [Amazon Verified Permissions]({{< relref "resources/amazon-verified-permissions.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/cognito.md) — 공식 지원표 18번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `ListUserPools` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/cognito-idp/list-user-pools.html)
