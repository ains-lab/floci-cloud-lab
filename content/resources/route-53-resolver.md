---
title: "Route 53 Resolver"
linkTitle: "연결 · 공식표 129"
description: "사내 DNS와 VPC의 DNS가 각자 맡은 이름을 서로 질의하도록 연결할 때 씁니다."
role: "connect"
api: "GetResolverEndpoint"
keywordsText: "연결 인바운드 또는 아웃바운드 엔드포인트, 서브넷 IP와 보안 그룹이 필요합니다. 아웃바운드는 도메인별 전달 규칙도 정합니다. GetResolverEndpoint에 엔드포인트 ID를 주고 ResolverEndpoint의 방향과 상태를 읽습니다. 사내 도메인 요청은 아웃바운드 규칙으로 사내 DNS 서버에 전달합니다. 규칙이 연결된 VPC와 목적지 DNS 주소를 대조합니다. "
weight: 129
url: /resources/route-53-resolver.html
---

## 최소 구성 {#setup}

인바운드 또는 아웃바운드 엔드포인트, 서브넷 IP와 보안 그룹이 필요합니다. 아웃바운드는 도메인별 전달 규칙도 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetResolverEndpoint`에 엔드포인트 ID를 주고 `ResolverEndpoint`의 방향과 상태를 읽습니다.

## 응용과 연계 {#apply}

사내 도메인 요청은 아웃바운드 규칙으로 사내 DNS 서버에 전달합니다. 규칙이 연결된 VPC와 목적지 DNS 주소를 대조합니다.

함께 읽기: [Route53]({{< relref "resources/route53.md" >}}) · [ELB v2]({{< relref "resources/elb-v2.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/route53resolver.md) — 공식 지원표 129번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetResolverEndpoint` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/route53resolver/get-resolver-endpoint.html)
