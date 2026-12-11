---
title: "Cognito Identity"
linkTitle: "신원·권한 · 공식표 019"
description: "앱에 로그인한 사람이 AWS 자원에 임시 권한으로 접근해야 할 때 씁니다."
role: "protect"
api: "DescribeIdentityPool"
keywordsText: "신원·권한 자격 증명 풀, 신뢰할 로그인 제공자, 인증 사용자에게 할당할 IAM 역할을 준비합니다. DescribeIdentityPool에 풀 ID를 넣고 CognitoIdentityProviders와 비인증 사용자 허용 여부를 확인합니다. 풀 정보 자체는 임시 자격 증명이 아닙니다. Cognito 사용자 풀에서 받은 로그인 토큰을 교환한 뒤 사용자별 S3 접두사에만 접근하도록 역할을 제한합니다. "
weight: 19
url: /resources/cognito-identity.html
---

## 최소 구성 {#setup}

자격 증명 풀, 신뢰할 로그인 제공자, 인증 사용자에게 할당할 IAM 역할을 준비합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeIdentityPool`에 풀 ID를 넣고 `CognitoIdentityProviders`와 비인증 사용자 허용 여부를 확인합니다. 풀 정보 자체는 임시 자격 증명이 아닙니다.

## 응용과 연계 {#apply}

Cognito 사용자 풀에서 받은 로그인 토큰을 교환한 뒤 사용자별 S3 접두사에만 접근하도록 역할을 제한합니다.

함께 읽기: [Cognito]({{< relref "resources/cognito.md" >}}) · [S3]({{< relref "resources/s3.md" >}}) · [STS]({{< relref "resources/sts.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/cognitoidentity.md) — 공식 지원표 19번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeIdentityPool` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/cognito-identity/describe-identity-pool.html)
