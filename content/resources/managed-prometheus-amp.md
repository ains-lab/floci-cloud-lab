---
title: "Managed Prometheus (AMP)"
linkTitle: "관측·복구 · 공식표 121"
description: "여러 앱이 내보낸 Prometheus 지표를 같은 작업 공간에 모아 질의할 때 씁니다."
role: "observe"
api: "DescribeWorkspace"
keywordsText: "관측·복구 작업 공간과 지표 수집기를 준비합니다. 수집기에는 전송 주소와 쓰기 권한이 필요합니다. DescribeWorkspace에 작업 공간 ID를 주고 workspace.status와 prometheusEndpoint를 확인합니다. 주소가 있어도 표본이 들어온 것은 아닙니다. 수집기의 원격 쓰기 대상을 맞춘 뒤 Grafana에서 특정 시계열을 조회합니다. 작업 공간 생성과 실제 지표 수신을 따로 점검합니다. "
weight: 121
url: /resources/managed-prometheus-amp.html
---

## 최소 구성 {#setup}

작업 공간과 지표 수집기를 준비합니다. 수집기에는 전송 주소와 쓰기 권한이 필요합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeWorkspace`에 작업 공간 ID를 주고 `workspace.status`와 `prometheusEndpoint`를 확인합니다. 주소가 있어도 표본이 들어온 것은 아닙니다.

## 응용과 연계 {#apply}

수집기의 원격 쓰기 대상을 맞춘 뒤 Grafana에서 특정 시계열을 조회합니다. 작업 공간 생성과 실제 지표 수신을 따로 점검합니다.

함께 읽기: [EKS]({{< relref "resources/eks.md" >}}) · [CloudWatch Metrics]({{< relref "resources/cloudwatch-metrics.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/managed-prometheus.md) — 공식 지원표 121번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeWorkspace` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/amp/describe-workspace.html)
