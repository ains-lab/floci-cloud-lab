---
title: "ACM"
linkTitle: "신원·권한 · 공식표 086"
description: "HTTPS를 제공할 도메인의 인증서와 갱신 상태를 관리합니다."
role: "protect"
api: "DescribeCertificate"
keywordsText: "신원·권한 도메인 이름과 인증서 ARN, 소유권 확인 방법을 준비합니다. 인증서를 연결할 서비스의 리전 요건도 확인합니다. DescribeCertificate에 ARN을 넣고 Certificate.Status와 DomainValidationOptions를 봅니다. 검증 대기와 발급 완료를 구분합니다. ELB v2의 HTTPS 리스너가 가리키는 인증서 ARN과 요청할 호스트 이름을 대조합니다. 실제 TLS 연결은 별도로 점검합니다. "
weight: 86
url: /resources/acm.html
---

## 최소 구성 {#setup}

도메인 이름과 인증서 ARN, 소유권 확인 방법을 준비합니다. 인증서를 연결할 서비스의 리전 요건도 확인합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeCertificate`에 ARN을 넣고 `Certificate.Status`와 `DomainValidationOptions`를 봅니다. 검증 대기와 발급 완료를 구분합니다.

## 응용과 연계 {#apply}

ELB v2의 HTTPS 리스너가 가리키는 인증서 ARN과 요청할 호스트 이름을 대조합니다. 실제 TLS 연결은 별도로 점검합니다.

함께 읽기: [ELB v2]({{< relref "resources/elb-v2.md" >}}) · [CloudHSM v2]({{< relref "resources/cloudhsm-v2.md" >}}) · [KMS]({{< relref "resources/kms.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/acm.md) — 공식 지원표 86번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeCertificate` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/acm/describe-certificate.html)
