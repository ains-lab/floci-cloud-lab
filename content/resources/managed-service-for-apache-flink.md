---
title: "Managed Service for Apache Flink"
linkTitle: "실행 · 공식표 024"
description: "스트림에서 최근 몇 분간의 합계처럼 시간이 지나는 동안 계속 변하는 값을 계산할 때 씁니다."
role: "run"
api: "DescribeApplication"
keywordsText: "실행 Flink 애플리케이션, 작업 코드와 실행 역할을 준비하고 입력 스트림과 출력 대상을 정합니다. DescribeApplication에 앱 이름을 넣어 ApplicationDetail의 상태와 버전을 확인합니다. 상태 조회는 실제 작업 코드가 데이터를 처리했다는 의미가 아닙니다. Kinesis의 주문 이벤트를 분 단위로 합쳐 결과 저장소에 기록합니다. 입력 이벤트 시각과 집계 창을 대조해 어떤 주문이 합계에 들어갔는지 봅니다. "
weight: 24
url: /resources/managed-service-for-apache-flink.html
---

## 최소 구성 {#setup}

Flink 애플리케이션, 작업 코드와 실행 역할을 준비하고 입력 스트림과 출력 대상을 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeApplication`에 앱 이름을 넣어 `ApplicationDetail`의 상태와 버전을 확인합니다. 상태 조회는 실제 작업 코드가 데이터를 처리했다는 의미가 아닙니다.

## 응용과 연계 {#apply}

Kinesis의 주문 이벤트를 분 단위로 합쳐 결과 저장소에 기록합니다. 입력 이벤트 시각과 집계 창을 대조해 어떤 주문이 합계에 들어갔는지 봅니다.

함께 읽기: [Kinesis]({{< relref "resources/kinesis.md" >}}) · [Data Firehose]({{< relref "resources/data-firehose.md" >}}) · [MSK]({{< relref "resources/msk.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/kinesisanalytics.md) — 공식 지원표 24번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeApplication` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/kinesisanalyticsv2/describe-application.html)
