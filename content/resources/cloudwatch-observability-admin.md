---
title: "CloudWatch Observability Admin"
linkTitle: "관측·복구 · 공식표 038"
description: "관측 데이터에 자원 태그를 붙일 준비가 계정과 리전에 되어 있는지 확인할 때 씁니다."
role: "observe"
api: "GetTelemetryEnrichmentStatus"
keywordsText: "관측·복구 대상 리전을 정합니다. 태그 기능을 시작하면 Resource Explorer에 태그를 찾는 관리형 뷰가 생깁니다. GetTelemetryEnrichmentStatus로 Status를 읽습니다. 실행 중이면 AwsResourceExplorerManagedViewArn도 확인하고, 한 번도 시작하지 않은 리전의 404와 중지 상태를 구별합니다. Resource Explorer에서 같은 뷰 ARN을 조회해 태그의 출처를 확인합니다. 이 설정이 켜졌다고 해서 특정 로그에 태그가 실제로 붙었다는 뜻은 아닙니다. "
weight: 38
url: /resources/cloudwatch-observability-admin.html
---

**버전 안내:** 설치된 2.6.0의 지원표에는 없는 항목입니다. 아래 내용은 이후 공식 문서가 설명하는 범위이며 이 설치에서 실행한 로그가 아닙니다.

## 최소 구성 {#setup}

대상 리전을 정합니다. 태그 기능을 시작하면 Resource Explorer에 태그를 찾는 관리형 뷰가 생깁니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetTelemetryEnrichmentStatus`로 `Status`를 읽습니다. 실행 중이면 `AwsResourceExplorerManagedViewArn`도 확인하고, 한 번도 시작하지 않은 리전의 404와 중지 상태를 구별합니다.

## 응용과 연계 {#apply}

Resource Explorer에서 같은 뷰 ARN을 조회해 태그의 출처를 확인합니다. 이 설정이 켜졌다고 해서 특정 로그에 태그가 실제로 붙었다는 뜻은 아닙니다.

함께 읽기: [Resource Explorer]({{< relref "resources/resource-explorer.md" >}}) · [CloudWatch Metrics]({{< relref "resources/cloudwatch-metrics.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/observabilityadmin.md) — 공식 지원표 38번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetTelemetryEnrichmentStatus` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/observabilityadmin/get-telemetry-enrichment-status.html)
