---
title: "EKS"
linkTitle: "실행 · 공식표 101"
description: "컨테이너 워크로드를 Kubernetes API로 운영할 클러스터가 필요할 때 씁니다."
role: "run"
api: "DescribeCluster"
keywordsText: "실행 클러스터, 역할, VPC 서브넷을 정합니다. Pod 실행에는 노드나 다른 실행 용량도 필요합니다. DescribeCluster에 이름을 넣어 cluster.status, version과 endpoint를 읽습니다. 이 세 값이 Pod의 준비 상태를 대신하지는 않습니다. ECR의 이미지를 Deployment에 지정한 뒤 Kubernetes에서 실제 Pod와 서비스 엔드포인트를 확인합니다. 로컬 실행 여부는 클러스터 백엔드에 따릅니다. "
weight: 101
url: /resources/eks.html
---

## 최소 구성 {#setup}

클러스터, 역할, VPC 서브넷을 정합니다. Pod 실행에는 노드나 다른 실행 용량도 필요합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeCluster`에 이름을 넣어 `cluster.status`, `version`과 `endpoint`를 읽습니다. 이 세 값이 Pod의 준비 상태를 대신하지는 않습니다.

## 응용과 연계 {#apply}

ECR의 이미지를 Deployment에 지정한 뒤 Kubernetes에서 실제 Pod와 서비스 엔드포인트를 확인합니다. 로컬 실행 여부는 클러스터 백엔드에 따릅니다.

함께 읽기: [ECR]({{< relref "resources/ecr.md" >}}) · [ECS]({{< relref "resources/ecs.md" >}}) · [Managed Prometheus (AMP)]({{< relref "resources/managed-prometheus-amp.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/eks.md) — 공식 지원표 101번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeCluster` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/eks/describe-cluster.html)
