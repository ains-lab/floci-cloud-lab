---
title: "Payment Cryptography data plane"
linkTitle: "신원·권한 · 공식표 027"
description: "받은 결제 메시지가 예상한 키로 만들어졌고 내용이 바뀌지 않았는지 검사합니다."
role: "protect"
api: "GenerateMac · VerifyMac"
keywordsText: "신원·권한 합성 메시지, MAC 생성·검증 용도의 테스트 키, 양쪽이 사용할 알고리즘을 준비합니다. GenerateMac으로 얻은 Mac을 같은 입력과 함께 VerifyMac에 전달합니다. 한 바이트를 바꾼 대조 메시지는 원래 인증 코드로 검증되지 않아야 합니다. 결제 수신기는 관리 API에서 선택한 키 식별자를 사용해 메시지를 검증한 뒤 처리합니다. 메시지 인증과 결제 승인은 별도 단계입니다. "
weight: 27
url: /resources/payment-cryptography-data-plane.html
---

## 최소 구성 {#setup}

합성 메시지, MAC 생성·검증 용도의 테스트 키, 양쪽이 사용할 알고리즘을 준비합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GenerateMac`으로 얻은 `Mac`을 같은 입력과 함께 `VerifyMac`에 전달합니다. 한 바이트를 바꾼 대조 메시지는 원래 인증 코드로 검증되지 않아야 합니다.

## 응용과 연계 {#apply}

결제 수신기는 관리 API에서 선택한 키 식별자를 사용해 메시지를 검증한 뒤 처리합니다. 메시지 인증과 결제 승인은 별도 단계입니다.

함께 읽기: [Payment Cryptography]({{< relref "resources/payment-cryptography.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/payment-cryptography-data.md) — 공식 지원표 27번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GenerateMac` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/payment-cryptography-data/generate-mac.html)
