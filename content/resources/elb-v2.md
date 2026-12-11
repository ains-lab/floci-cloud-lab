---
title: "ELB v2"
linkTitle: "연결 · 공식표 102"
description: "하나의 접속 주소 뒤에 여러 서버를 두고 경로나 포트에 따라 트래픽을 나눌 때 씁니다."
role: "connect"
api: "DescribeLoadBalancers"
keywordsText: "연결 로드 밸런서, 리스너, 대상 그룹과 상태 점검을 구성합니다. HTTP 경로 분기는 애플리케이션 로드 밸런서를 사용합니다. DescribeLoadBalancers에서 Type과 DNSName을 읽습니다. 특정 경로의 전달 대상을 보려면 해당 리스너의 규칙도 조회합니다. 교정본 URL만 별도 ECS 대상 그룹에 연결합니다. 리스너 규칙에서 경로·우선순위·대상 그룹 ARN을 대조합니다. "
weight: 102
url: /resources/elb-v2.html
---

## 최소 구성 {#setup}

로드 밸런서, 리스너, 대상 그룹과 상태 점검을 구성합니다. HTTP 경로 분기는 애플리케이션 로드 밸런서를 사용합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeLoadBalancers`에서 `Type`과 `DNSName`을 읽습니다. 특정 경로의 전달 대상을 보려면 해당 리스너의 규칙도 조회합니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws elbv2 describe-load-balancers --query "LoadBalancers[].LoadBalancerName"
```

## 응용과 연계 {#apply}

교정본 URL만 별도 ECS 대상 그룹에 연결합니다. 리스너 규칙에서 경로·우선순위·대상 그룹 ARN을 대조합니다.

함께 읽기: [ECS]({{< relref "resources/ecs.md" >}}) · [Global Accelerator]({{< relref "resources/global-accelerator.md" >}}) · [Route53]({{< relref "resources/route53.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/elb.md) — 공식 지원표 102번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeLoadBalancers` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/elbv2/describe-load-balancers.html)
- [실제 기록 · 실습 63 · 같은 주소에서 교정본 요청만 다른 서버로 보내기]({{< relref "lab-63-alb-path-rule.md" >}})
