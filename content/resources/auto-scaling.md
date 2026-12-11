---
title: "Auto Scaling"
linkTitle: "실행 · 공식표 105"
description: "여러 EC2 인스턴스를 그룹으로 관리하면서 필요한 대수를 일정 범위 안에서 유지합니다."
role: "run"
api: "DescribeAutoScalingGroups"
keywordsText: "실행 시작 템플릿, 서브넷, 최소·최대·희망 대수를 정합니다. 최대 대수는 지금 요청한 대수와 다릅니다. DescribeAutoScalingGroups에 그룹 이름을 넣고 MinSize, MaxSize, DesiredCapacity, 현재 인스턴스 목록을 비교합니다. ELB v2 대상 그룹을 연결한 뒤 그룹의 인스턴스 수와 요청을 받을 수 있는 정상 대상 수를 구분해 봅니다. "
weight: 105
url: /resources/auto-scaling.html
---

## 최소 구성 {#setup}

시작 템플릿, 서브넷, 최소·최대·희망 대수를 정합니다. 최대 대수는 지금 요청한 대수와 다릅니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeAutoScalingGroups`에 그룹 이름을 넣고 `MinSize`, `MaxSize`, `DesiredCapacity`, 현재 인스턴스 목록을 비교합니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws autoscaling describe-auto-scaling-groups --query "AutoScalingGroups[].DesiredCapacity"
```

## 응용과 연계 {#apply}

ELB v2 대상 그룹을 연결한 뒤 그룹의 인스턴스 수와 요청을 받을 수 있는 정상 대상 수를 구분해 봅니다.

함께 읽기: [ELB v2]({{< relref "resources/elb-v2.md" >}}) · [ELB Classic (v1)]({{< relref "resources/elb-classic-v1.md" >}}) · [Elastic Beanstalk]({{< relref "resources/elastic-beanstalk.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/autoscaling.md) — 공식 지원표 105번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeAutoScalingGroups` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/autoscaling/describe-auto-scaling-groups.html)
- [실제 기록 · 실습 64 · 두 AZ에 배포를 준비하되 인스턴스는 아직 띄우지 않기]({{< relref "lab-64-asg-zero-capacity.md" >}})
