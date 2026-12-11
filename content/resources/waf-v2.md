---
title: "WAF v2"
linkTitle: "신원·권한 · 공식표 104"
description: "웹 요청이 앱에 닿기 전에 허용·차단할 조건을 규칙으로 관리합니다."
role: "protect"
api: "GetWebACL"
keywordsText: "신원·권한 웹 ACL, 적용 범위, 기본 동작과 우선순위가 있는 규칙을 정합니다. 보호할 자원에 연결해야 합니다. GetWebACL에 이름·ID·범위를 넣어 WebACL.Rules와 DefaultAction을 확인합니다. 설정 조회는 특정 요청의 차단 증거가 아닙니다. CloudFront나 지역 로드 밸런서와 범위가 맞는 ACL을 선택합니다. 승인된 시험 요청과 WAF 기록을 대조해 어떤 규칙이 적용됐는지 확인합니다. "
weight: 104
url: /resources/waf-v2.html
---

## 최소 구성 {#setup}

웹 ACL, 적용 범위, 기본 동작과 우선순위가 있는 규칙을 정합니다. 보호할 자원에 연결해야 합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetWebACL`에 이름·ID·범위를 넣어 `WebACL.Rules`와 `DefaultAction`을 확인합니다. 설정 조회는 특정 요청의 차단 증거가 아닙니다.

## 응용과 연계 {#apply}

CloudFront나 지역 로드 밸런서와 범위가 맞는 ACL을 선택합니다. 승인된 시험 요청과 WAF 기록을 대조해 어떤 규칙이 적용됐는지 확인합니다.

함께 읽기: [CloudFront]({{< relref "resources/cloudfront.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/wafv2.md) — 공식 지원표 104번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetWebACL` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/wafv2/get-web-acl.html)
