---
title: "AWS Signer"
linkTitle: "신원·권한 · 공식표 112"
description: "배포할 파일을 어느 서명 기준으로 승인했는지 확인할 때 씁니다."
role: "protect"
api: "GetSigningProfile"
keywordsText: "신원·권한 서명 대상에 맞는 플랫폼과 서명 프로필 이름을 정합니다. 프로필은 개별 서명 작업과 다릅니다. GetSigningProfile에 프로필 이름을 넣고 platformId와 status를 읽습니다. 프로필이 유효해도 특정 파일이 서명됐다는 뜻은 아닙니다. Lambda 코드 서명에서 허용할 게시자를 정할 때 프로필 버전 ARN을 대조합니다. 실제 패키지의 서명 유효성은 배포 단계에서 따로 검사합니다. "
weight: 112
url: /resources/aws-signer.html
---

## 최소 구성 {#setup}

서명 대상에 맞는 플랫폼과 서명 프로필 이름을 정합니다. 프로필은 개별 서명 작업과 다릅니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetSigningProfile`에 프로필 이름을 넣고 `platformId`와 `status`를 읽습니다. 프로필이 유효해도 특정 파일이 서명됐다는 뜻은 아닙니다.

## 응용과 연계 {#apply}

Lambda 코드 서명에서 허용할 게시자를 정할 때 프로필 버전 ARN을 대조합니다. 실제 패키지의 서명 유효성은 배포 단계에서 따로 검사합니다.

함께 읽기: [Lambda]({{< relref "resources/lambda.md" >}}) · [ECR]({{< relref "resources/ecr.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/signer.md) — 공식 지원표 112번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetSigningProfile` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/signer/get-signing-profile.html)
