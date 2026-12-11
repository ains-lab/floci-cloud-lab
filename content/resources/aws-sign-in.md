---
title: "AWS Sign-In"
linkTitle: "신원·권한 · 공식표 016"
description: "브라우저에서 사용자가 동의한 뒤 CLI 로그인으로 이어지는 흐름을 다룹니다."
role: "protect"
api: "AuthorizeOAuth2Access"
keywordsText: "신원·권한 로그인 클라이언트, 등록된 리디렉션 주소, 승인 세션을 준비합니다. 로컬 시연에는 실사용 계정을 쓰지 않습니다. AuthorizeOAuth2Access로 승인 단계를 진행하고 성공 시 리디렉션의 인증 코드 유무를 확인합니다. 코드나 이후 발급된 토큰은 로그에 남기지 않습니다. CLI는 받은 코드를 토큰 교환 단계로 넘깁니다. 로그인이 끝난 뒤 STS로 주체를 조회해 의도한 계정으로 접속했는지 확인합니다. "
weight: 16
url: /resources/aws-sign-in.html
---

## 최소 구성 {#setup}

로그인 클라이언트, 등록된 리디렉션 주소, 승인 세션을 준비합니다. 로컬 시연에는 실사용 계정을 쓰지 않습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`AuthorizeOAuth2Access`로 승인 단계를 진행하고 성공 시 리디렉션의 인증 코드 유무를 확인합니다. 코드나 이후 발급된 토큰은 로그에 남기지 않습니다.

## 응용과 연계 {#apply}

CLI는 받은 코드를 토큰 교환 단계로 넘깁니다. 로그인이 끝난 뒤 STS로 주체를 조회해 의도한 계정으로 접속했는지 확인합니다.

함께 읽기: [STS]({{< relref "resources/sts.md" >}}) · [IAM]({{< relref "resources/iam.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/iam.md?plain=1#L12) — 공식 지원표 16번. 구성 설명과 예시는 실행 기록이 아닙니다.
