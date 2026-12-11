---
title: "ELB Classic (v1)"
linkTitle: "연결 · 공식표 103"
description: "기존 Classic Load Balancer에서 어떤 인스턴스가 서비스 대상인지 확인합니다."
role: "connect"
api: "DescribeInstanceHealth"
keywordsText: "연결 클래식 로드 밸런서 이름, 등록할 EC2 인스턴스, 리스너와 상태 점검을 준비합니다. v2의 대상 그룹과는 구조가 다릅니다. DescribeInstanceHealth에 로드 밸런서 이름을 넣고 InstanceStates의 인스턴스 ID, State와 사유를 확인합니다. 배포 시 EC2 자체의 상태와 로드 밸런서가 보는 InService 여부를 대조합니다. 둘이 다르면 상태 점검 경로나 포트를 먼저 확인합니다. "
weight: 103
url: /resources/elb-classic-v1.html
---

## 최소 구성 {#setup}

클래식 로드 밸런서 이름, 등록할 EC2 인스턴스, 리스너와 상태 점검을 준비합니다. v2의 대상 그룹과는 구조가 다릅니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeInstanceHealth`에 로드 밸런서 이름을 넣고 `InstanceStates`의 인스턴스 ID, `State`와 사유를 확인합니다.

## 응용과 연계 {#apply}

배포 시 EC2 자체의 상태와 로드 밸런서가 보는 `InService` 여부를 대조합니다. 둘이 다르면 상태 점검 경로나 포트를 먼저 확인합니다.

함께 읽기: [EC2]({{< relref "resources/ec2.md" >}}) · [ELB v2]({{< relref "resources/elb-v2.md" >}}) · [Auto Scaling]({{< relref "resources/auto-scaling.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/elb-classic.md) — 공식 지원표 103번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeInstanceHealth` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/elb/describe-instance-health.html)
