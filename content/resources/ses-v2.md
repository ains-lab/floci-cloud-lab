---
title: "SES v2"
linkTitle: "조정 · 공식표 092"
description: "메일을 보내기 전에 발신 도메인이나 주소가 검증됐는지 확인할 때 씁니다."
role: "coordinate"
api: "GetEmailIdentity"
keywordsText: "조정 발신 자격 증명으로 사용할 도메인 또는 메일 주소를 등록하고 검증 절차를 준비합니다. GetEmailIdentity에 도메인이나 주소를 넣어 VerifiedForSendingStatus와 DKIM 상태를 봅니다. 수신함 도착 여부와는 별개입니다. 도메인 검증에 필요한 DNS 레코드를 Route53 설정과 대조합니다. SES 템플릿이 있어도 발신 자격 증명이 검증되지 않으면 별도 조치가 필요합니다. "
weight: 92
url: /resources/ses-v2.html
---

## 최소 구성 {#setup}

발신 자격 증명으로 사용할 도메인 또는 메일 주소를 등록하고 검증 절차를 준비합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetEmailIdentity`에 도메인이나 주소를 넣어 `VerifiedForSendingStatus`와 DKIM 상태를 봅니다. 수신함 도착 여부와는 별개입니다.

## 응용과 연계 {#apply}

도메인 검증에 필요한 DNS 레코드를 Route53 설정과 대조합니다. SES 템플릿이 있어도 발신 자격 증명이 검증되지 않으면 별도 조치가 필요합니다.

함께 읽기: [Route53]({{< relref "resources/route53.md" >}}) · [SES]({{< relref "resources/ses.md" >}}) · [SNS]({{< relref "resources/sns.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/ses.md?plain=1#L335) — 공식 지원표 92번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetEmailIdentity` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/sesv2/get-email-identity.html)
