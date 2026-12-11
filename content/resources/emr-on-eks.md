---
title: "EMR on EKS"
linkTitle: "실행 · 공식표 078"
description: "이미 사용하는 Kubernetes 클러스터 안에서 Spark 작업을 운영할 때 씁니다."
role: "run"
api: "DescribeVirtualCluster"
keywordsText: "실행 EKS 클러스터의 네임스페이스와 이를 가리키는 EMR 가상 클러스터, 작업 실행 역할을 정합니다. DescribeVirtualCluster에 가상 클러스터 ID를 넣고 virtualCluster.containerProvider의 EKS 정보와 상태를 확인합니다. 작업 제출기는 가상 클러스터 ID를, 운영자는 대응하는 EKS 네임스페이스를 사용합니다. 매핑만으로 실제 작업 Pod의 성공을 판단하지 않습니다. "
weight: 78
url: /resources/emr-on-eks.html
---

## 최소 구성 {#setup}

EKS 클러스터의 네임스페이스와 이를 가리키는 EMR 가상 클러스터, 작업 실행 역할을 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeVirtualCluster`에 가상 클러스터 ID를 넣고 `virtualCluster.containerProvider`의 EKS 정보와 상태를 확인합니다.

## 응용과 연계 {#apply}

작업 제출기는 가상 클러스터 ID를, 운영자는 대응하는 EKS 네임스페이스를 사용합니다. 매핑만으로 실제 작업 Pod의 성공을 판단하지 않습니다.

함께 읽기: [EKS]({{< relref "resources/eks.md" >}}) · [EMR]({{< relref "resources/emr.md" >}}) · [EMR Serverless]({{< relref "resources/emr-serverless.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/emr-containers.md) — 공식 지원표 78번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeVirtualCluster` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/emr-containers/describe-virtual-cluster.html)
