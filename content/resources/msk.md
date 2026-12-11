---
title: "MSK"
linkTitle: "조정 · 공식표 064"
description: "주문 이벤트를 여러 앱이 각자 읽게 하려 할 때 Kafka 메시지를 맡길 클러스터가 준비됐는지 확인합니다."
role: "coordinate"
api: "DescribeCluster"
keywordsText: "조정 실습용 MSK 클러스터 orders-stream을 준비합니다. 문서 예시는 Kafka 3.6.1, 브로커 한 대, 유형 kafka.m5.large와 클라이언트 서브넷 하나를 사용합니다. 생성한 클러스터의 ARN을 기록합니다. DescribeCluster의 ClusterArn에 orders-stream의 ARN을 넣습니다. ClusterInfo에서 ClusterName을 맞추고 State를 읽습니다. ACTIVE는 클러스터 상태이지 소비자가 메시지를 읽었다는 뜻이 아닙니다. 실제 Redpanda 엔진이 있는 환경에서 같은 ARN으로 GetBootstrapBrokers를 호출해 접속 주소를 주문 발행 앱과 재고 소비 앱에 전달합니다. 같은 토픽에서 주문 ID가 일치하는지 봅니다. 모의 모드는 메시지를 중계하지 않습니다. "
weight: 64
url: /resources/msk.html
---

## 최소 구성 {#setup}

실습용 MSK 클러스터 orders-stream을 준비합니다. 문서 예시는 Kafka 3.6.1, 브로커 한 대, 유형 kafka.m5.large와 클라이언트 서브넷 하나를 사용합니다. 생성한 클러스터의 ARN을 기록합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeCluster`의 ClusterArn에 orders-stream의 ARN을 넣습니다. ClusterInfo에서 ClusterName을 맞추고 State를 읽습니다. ACTIVE는 클러스터 상태이지 소비자가 메시지를 읽었다는 뜻이 아닙니다.

## 응용과 연계 {#apply}

실제 Redpanda 엔진이 있는 환경에서 같은 ARN으로 `GetBootstrapBrokers`를 호출해 접속 주소를 주문 발행 앱과 재고 소비 앱에 전달합니다. 같은 토픽에서 주문 ID가 일치하는지 봅니다. 모의 모드는 메시지를 중계하지 않습니다.

함께 읽기: [Kinesis]({{< relref "resources/kinesis.md" >}}) · [Managed Service for Apache Flink]({{< relref "resources/managed-service-for-apache-flink.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/msk.md) — 공식 지원표 64번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeCluster` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/kafka/describe-cluster.html)
