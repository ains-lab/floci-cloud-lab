---
title: "BCM Pricing Calculator"
linkTitle: "비용·거버넌스 · 공식표 143"
description: "인스턴스 수나 사양을 바꿀 때 예상 비용을 시나리오별로 비교합니다."
role: "govern"
api: "GetWorkloadEstimate"
keywordsText: "비용·거버넌스 비교할 사용량과 워크로드 견적을 준비하고 각 견적의 식별자를 보관합니다. GetWorkloadEstimate에 견적 ID를 넣어 계산 상태, 통화, 예상 합계를 읽습니다. 조건이 같은 두 안을 비교합니다. 계산한 견적을 배포 승인 자료에 첨부하고 운영 후에는 같은 기간의 Cost Explorer 값과 비교합니다. 견적 자체는 청구 금액이 아닙니다. "
weight: 143
url: /resources/bcm-pricing-calculator.html
---

## 최소 구성 {#setup}

비교할 사용량과 워크로드 견적을 준비하고 각 견적의 식별자를 보관합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetWorkloadEstimate`에 견적 ID를 넣어 계산 상태, 통화, 예상 합계를 읽습니다. 조건이 같은 두 안을 비교합니다.

## 응용과 연계 {#apply}

계산한 견적을 배포 승인 자료에 첨부하고 운영 후에는 같은 기간의 Cost Explorer 값과 비교합니다. 견적 자체는 청구 금액이 아닙니다.

함께 읽기: [Cost Explorer]({{< relref "resources/cost-explorer.md" >}}) · [Pricing]({{< relref "resources/pricing.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/bcm-pricing-calculator.md) — 공식 지원표 143번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetWorkloadEstimate` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/bcm-pricing-calculator/get-workload-estimate.html)
