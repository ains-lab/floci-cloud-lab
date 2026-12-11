---
title: "AWS Network Firewall"
linkTitle: "신원·권한 · 공식표 113"
description: "여러 서브넷의 트래픽에 같은 검사 규칙을 적용할 때 씁니다."
role: "protect"
api: "DescribeFirewallPolicy"
keywordsText: "신원·권한 규칙 그룹과 방화벽 정책을 준비합니다. 실제 패킷을 검사하려면 방화벽 엔드포인트와 이를 지나는 라우팅도 필요합니다. DescribeFirewallPolicy에 정책 ARN을 넣고 FirewallPolicy 안에서 연결된 규칙 그룹과 기본 동작을 읽습니다. VPC 라우트 테이블에서 보호할 서브넷의 다음 홉을 확인합니다. 정책에 규칙이 있어도 트래픽이 엔드포인트를 지나지 않으면 검사되지 않습니다. "
weight: 113
url: /resources/aws-network-firewall.html
---

## 최소 구성 {#setup}

규칙 그룹과 방화벽 정책을 준비합니다. 실제 패킷을 검사하려면 방화벽 엔드포인트와 이를 지나는 라우팅도 필요합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeFirewallPolicy`에 정책 ARN을 넣고 `FirewallPolicy` 안에서 연결된 규칙 그룹과 기본 동작을 읽습니다.

## 응용과 연계 {#apply}

VPC 라우트 테이블에서 보호할 서브넷의 다음 홉을 확인합니다. 정책에 규칙이 있어도 트래픽이 엔드포인트를 지나지 않으면 검사되지 않습니다.

함께 읽기: [EC2]({{< relref "resources/ec2.md" >}}) · [CloudWatch Logs]({{< relref "resources/cloudwatch-logs.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/network-firewall.md) — 공식 지원표 113번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeFirewallPolicy` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/network-firewall/describe-firewall-policy.html)
