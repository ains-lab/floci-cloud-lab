---
title: "Global Accelerator"
linkTitle: "연결 · 공식표 020"
description: "여러 리전의 서비스에 고정된 접속 IP를 하나의 진입점으로 제공할 때 씁니다."
role: "connect"
api: "DescribeAccelerator"
keywordsText: "연결 가속기, 프로토콜·포트를 지정한 리스너, 리전별 엔드포인트 그룹과 대상을 정합니다. DescribeAccelerator에 가속기 ARN을 넣어 Accelerator.DnsName과 IP 집합을 읽습니다. 로컬 설정만으로 전 세계 경로나 지연을 측정할 수는 없습니다. 리전별 ELB v2를 가속기 대상으로 등록합니다. 주소가 준비됐는지와 각 대상이 실제 요청을 처리할 수 있는지를 나누어 확인합니다. "
weight: 20
url: /resources/global-accelerator.html
---

## 최소 구성 {#setup}

가속기, 프로토콜·포트를 지정한 리스너, 리전별 엔드포인트 그룹과 대상을 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeAccelerator`에 가속기 ARN을 넣어 `Accelerator.DnsName`과 IP 집합을 읽습니다. 로컬 설정만으로 전 세계 경로나 지연을 측정할 수는 없습니다.

## 응용과 연계 {#apply}

리전별 ELB v2를 가속기 대상으로 등록합니다. 주소가 준비됐는지와 각 대상이 실제 요청을 처리할 수 있는지를 나누어 확인합니다.

함께 읽기: [ELB v2]({{< relref "resources/elb-v2.md" >}}) · [Route53]({{< relref "resources/route53.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/globalaccelerator.md) — 공식 지원표 20번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeAccelerator` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/globalaccelerator/describe-accelerator.html)
