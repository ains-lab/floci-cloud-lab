---
title: "AWS Budgets"
linkTitle: "비용·거버넌스 · 공식표 116"
description: "한 달 예산을 넘길 가능성이 있을 때 담당자에게 알릴 기준을 정합니다."
role: "govern"
api: "DescribeBudget"
keywordsText: "비용·거버넌스 계정, 예산 이름, 기간, 금액·통화 단위를 정합니다. 알림을 쓰려면 임계값과 수신자도 설정합니다. DescribeBudget에 계정 ID와 예산 이름을 넣어 BudgetLimit과 TimeUnit을 확인합니다. 월 예산의 일정 비율을 넘으면 SNS로 알리도록 설계합니다. 한도 조회는 지출 차단도, 실제 청구 알림의 전달 확인도 아닙니다. "
weight: 116
url: /resources/aws-budgets.html
---

## 최소 구성 {#setup}

계정, 예산 이름, 기간, 금액·통화 단위를 정합니다. 알림을 쓰려면 임계값과 수신자도 설정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeBudget`에 계정 ID와 예산 이름을 넣어 `BudgetLimit`과 `TimeUnit`을 확인합니다.

## 응용과 연계 {#apply}

월 예산의 일정 비율을 넘으면 SNS로 알리도록 설계합니다. 한도 조회는 지출 차단도, 실제 청구 알림의 전달 확인도 아닙니다.

함께 읽기: [SNS]({{< relref "resources/sns.md" >}}) · [AWS Account Management]({{< relref "resources/aws-account-management.md" >}}) · [Organizations]({{< relref "resources/organizations.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/budgets.md) — 공식 지원표 116번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeBudget` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/budgets/describe-budget.html)
