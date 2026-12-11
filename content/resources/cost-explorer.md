---
title: "Cost Explorer"
linkTitle: "비용·거버넌스 · 공식표 141"
description: "지난 기간에 어느 서비스나 계정의 비용이 컸는지 묶어서 볼 때 씁니다."
role: "govern"
api: "GetCostAndUsage"
keywordsText: "비용·거버넌스 조회 시작일·종료일, 일별 또는 월별 집계, 비용 지표와 그룹 기준을 정합니다. 종료일은 포함하지 않습니다. GetCostAndUsage에 기간과 UnblendedCost 같은 지표를 주고 ResultsByTime에서 금액과 통화를 확인합니다. 로컬 결과는 실제 청구서가 아닙니다. 월별 서비스 합계를 예산과 대조하고 차이가 큰 항목만 비용·사용량 보고서의 상세 행으로 내려가 조사합니다. "
weight: 141
url: /resources/cost-explorer.html
---

## 최소 구성 {#setup}

조회 시작일·종료일, 일별 또는 월별 집계, 비용 지표와 그룹 기준을 정합니다. 종료일은 포함하지 않습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetCostAndUsage`에 기간과 `UnblendedCost` 같은 지표를 주고 `ResultsByTime`에서 금액과 통화를 확인합니다. 로컬 결과는 실제 청구서가 아닙니다.

## 응용과 연계 {#apply}

월별 서비스 합계를 예산과 대조하고 차이가 큰 항목만 비용·사용량 보고서의 상세 행으로 내려가 조사합니다.

함께 읽기: [AWS Budgets]({{< relref "resources/aws-budgets.md" >}}) · [SNS]({{< relref "resources/sns.md" >}}) · [Pricing]({{< relref "resources/pricing.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/ce.md) — 공식 지원표 141번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetCostAndUsage` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/ce/get-cost-and-usage.html)
- [실제 기록 · 실습 10 · 버킷 소유자와 모의 비용을 따로 확인하기]({{< relref "lab-10-tags-cost.md" >}})
