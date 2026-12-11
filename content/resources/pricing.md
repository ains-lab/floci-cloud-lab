---
title: "Pricing"
linkTitle: "비용·거버넌스 · 공식표 140"
description: "특정 제품 조건에 맞는 공개 가격표를 찾아 예상 단가의 근거를 만들 때 씁니다."
role: "govern"
api: "GetProducts"
keywordsText: "비용·거버넌스 서비스 코드와 리전·인스턴스 유형 등 상품을 좁힐 속성을 준비합니다. GetProducts에 서비스 코드와 필터를 넣고 PriceList 안의 JSON 문자열을 해석합니다. 단위와 구매 조건이 같은 항목끼리 비교합니다. EC2 설계의 예상 사용 시간에 맞는 단가를 고릅니다. 실제 계정 비용은 할인·사용량을 반영하므로 Cost Explorer에서 별도로 봅니다. "
weight: 140
url: /resources/pricing.html
---

## 최소 구성 {#setup}

서비스 코드와 리전·인스턴스 유형 등 상품을 좁힐 속성을 준비합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetProducts`에 서비스 코드와 필터를 넣고 `PriceList` 안의 JSON 문자열을 해석합니다. 단위와 구매 조건이 같은 항목끼리 비교합니다.

## 응용과 연계 {#apply}

EC2 설계의 예상 사용 시간에 맞는 단가를 고릅니다. 실제 계정 비용은 할인·사용량을 반영하므로 Cost Explorer에서 별도로 봅니다.

함께 읽기: [Cost Explorer]({{< relref "resources/cost-explorer.md" >}}) · [EC2]({{< relref "resources/ec2.md" >}}) · [BCM Pricing Calculator]({{< relref "resources/bcm-pricing-calculator.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/pricing.md) — 공식 지원표 140번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetProducts` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/pricing/get-products.html)
