---
title: "Payment Cryptography"
linkTitle: "신원·권한 · 공식표 026"
description: "결제 메시지용 키의 용도와 상태를 관리할 때 씁니다. 메시지 자체의 검증은 별도 데이터 API가 맡습니다."
role: "protect"
api: "GetKey"
keywordsText: "신원·권한 실제 카드 정보가 아닌 테스트용 키를 준비하고 키 알고리즘, 허용 용도와 모드를 정합니다. GetKey에 키 식별자를 넣고 Key 안의 키 속성과 상태를 확인합니다. 원본 키 재료를 읽는 호출이 아닙니다. Payment Cryptography data plane으로 넘기기 전에 이 키로 메시지 인증 코드를 검증할 수 있는지 속성을 대조합니다. "
weight: 26
url: /resources/payment-cryptography.html
---

## 최소 구성 {#setup}

실제 카드 정보가 아닌 테스트용 키를 준비하고 키 알고리즘, 허용 용도와 모드를 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetKey`에 키 식별자를 넣고 `Key` 안의 키 속성과 상태를 확인합니다. 원본 키 재료를 읽는 호출이 아닙니다.

## 응용과 연계 {#apply}

Payment Cryptography data plane으로 넘기기 전에 이 키로 메시지 인증 코드를 검증할 수 있는지 속성을 대조합니다.

함께 읽기: [Payment Cryptography data plane]({{< relref "resources/payment-cryptography-data-plane.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/payment-cryptography.md) — 공식 지원표 26번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetKey` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/payment-cryptography/get-key.html)
