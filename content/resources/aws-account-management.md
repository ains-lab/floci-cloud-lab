---
title: "AWS Account Management"
linkTitle: "비용·거버넌스 · 공식표 044"
description: "비용이나 보안 문제를 누구에게 알려야 할지 확인할 때 계정에 용도별로 등록한 연락처를 조회합니다."
role: "govern"
api: "GetAlternateContact"
keywordsText: "비용·거버넌스 실습 계정에 SECURITY 대체 연락처 한 건을 등록합니다. 이름·직책·전화번호는 테스트용으로, 이메일은 security@example.com으로 지정합니다. GetAlternateContact에 AlternateContactType=SECURITY를 넣고 현재 계정을 조회할 때는 AccountId를 생략합니다. AlternateContact.EmailAddress가 등록한 주소인지 봅니다. 연락처가 없으면 ResourceNotFoundException입니다. 보안 알림 앱의 수신자 점검 단계에서 SECURITY 연락처의 이메일과 담당 팀 주소록을 대조합니다. 조회만으로 알림 메일이 발송된 것은 아닙니다. "
weight: 44
url: /resources/aws-account-management.html
---

## 최소 구성 {#setup}

실습 계정에 SECURITY 대체 연락처 한 건을 등록합니다. 이름·직책·전화번호는 테스트용으로, 이메일은 security@example.com으로 지정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetAlternateContact`에 AlternateContactType=SECURITY를 넣고 현재 계정을 조회할 때는 AccountId를 생략합니다. AlternateContact.EmailAddress가 등록한 주소인지 봅니다. 연락처가 없으면 ResourceNotFoundException입니다.

## 응용과 연계 {#apply}

보안 알림 앱의 수신자 점검 단계에서 SECURITY 연락처의 이메일과 담당 팀 주소록을 대조합니다. 조회만으로 알림 메일이 발송된 것은 아닙니다.

함께 읽기: [Organizations]({{< relref "resources/organizations.md" >}}) · [AWS Budgets]({{< relref "resources/aws-budgets.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/account.md) — 공식 지원표 44번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetAlternateContact` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/account/get-alternate-contact.html)
