---
title: "EMR"
linkTitle: "실행 · 공식표 077"
description: "여러 대의 서버에서 대용량 데이터를 처리하고 작업을 단계별로 추적할 때 씁니다."
role: "run"
api: "DescribeStep"
keywordsText: "실행 EMR 클러스터와 제출한 단계 하나가 필요합니다. 클러스터 ID와 단계 ID를 구분합니다. DescribeStep에 두 ID를 넣어 Step.Status.State와 실패 사유를 읽습니다. 단계가 끝나도 원하는 파일이 생성됐는지는 별도로 봅니다. S3 입력을 집계하는 단계라면 결과 접두사와 행 수를 확인한 뒤 다음 적재 작업을 시작합니다. "
weight: 77
url: /resources/emr.html
---

## 최소 구성 {#setup}

EMR 클러스터와 제출한 단계 하나가 필요합니다. 클러스터 ID와 단계 ID를 구분합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeStep`에 두 ID를 넣어 `Step.Status.State`와 실패 사유를 읽습니다. 단계가 끝나도 원하는 파일이 생성됐는지는 별도로 봅니다.

## 응용과 연계 {#apply}

S3 입력을 집계하는 단계라면 결과 접두사와 행 수를 확인한 뒤 다음 적재 작업을 시작합니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [EMR on EKS]({{< relref "resources/emr-on-eks.md" >}}) · [EMR Serverless]({{< relref "resources/emr-serverless.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/emr.md) — 공식 지원표 77번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeStep` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/emr/describe-step.html)
