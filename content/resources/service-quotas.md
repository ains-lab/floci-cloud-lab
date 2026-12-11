---
title: "Service Quotas"
linkTitle: "비용·거버넌스 · 공식표 115"
description: "새 작업에 필요한 용량이 계정의 서비스 한도를 넘는지 미리 볼 때 씁니다."
role: "govern"
api: "GetServiceQuota"
keywordsText: "비용·거버넌스 서비스 코드, 할당량 코드, 대상 리전을 정합니다. 기본 한도와 계정에 적용된 한도를 구분합니다. GetServiceQuota에 두 코드를 넣고 Quota.Value와 Unit을 읽습니다. 에뮬레이터의 값은 AWS 계정의 실제 한도가 아닙니다. EC2를 늘리기 전에 필요한 vCPU와 현재 사용량을 함께 계산해 한도와 비교합니다. 한도 값만으로 남은 용량을 알 수는 없습니다. "
weight: 115
url: /resources/service-quotas.html
---

## 최소 구성 {#setup}

서비스 코드, 할당량 코드, 대상 리전을 정합니다. 기본 한도와 계정에 적용된 한도를 구분합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetServiceQuota`에 두 코드를 넣고 `Quota.Value`와 `Unit`을 읽습니다. 에뮬레이터의 값은 AWS 계정의 실제 한도가 아닙니다.

## 응용과 연계 {#apply}

EC2를 늘리기 전에 필요한 vCPU와 현재 사용량을 함께 계산해 한도와 비교합니다. 한도 값만으로 남은 용량을 알 수는 없습니다.

함께 읽기: [EC2]({{< relref "resources/ec2.md" >}}) · [Application Auto Scaling]({{< relref "resources/application-auto-scaling.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/servicequotas.md) — 공식 지원표 115번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetServiceQuota` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/service-quotas/get-service-quota.html)
