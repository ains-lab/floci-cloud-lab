---
title: "Data Firehose"
linkTitle: "조정 · 공식표 080"
description: "작은 레코드를 매번 파일로 쓰지 않고 묶어서 목적지에 보낼 때 씁니다."
role: "coordinate"
api: "DescribeDeliveryStream"
keywordsText: "조정 전송 스트림과 목적지, 버퍼의 크기·대기 시간, 목적지에 쓸 역할을 정합니다. DescribeDeliveryStream에 스트림 이름을 넣고 DeliveryStreamDescription.Destinations에서 버킷과 압축 설정을 읽습니다. 로그를 S3에 모을 때 생산자의 접수 응답과 파일 도착 시점이 다릅니다. 압축 파일을 열어 기대한 레코드가 들어 있는지 대조합니다. "
weight: 80
url: /resources/data-firehose.html
---

## 최소 구성 {#setup}

전송 스트림과 목적지, 버퍼의 크기·대기 시간, 목적지에 쓸 역할을 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeDeliveryStream`에 스트림 이름을 넣고 `DeliveryStreamDescription.Destinations`에서 버킷과 압축 설정을 읽습니다.

## 응용과 연계 {#apply}

로그를 S3에 모을 때 생산자의 접수 응답과 파일 도착 시점이 다릅니다. 압축 파일을 열어 기대한 레코드가 들어 있는지 대조합니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [Kinesis]({{< relref "resources/kinesis.md" >}}) · [Managed Service for Apache Flink]({{< relref "resources/managed-service-for-apache-flink.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/firehose.md) — 공식 지원표 80번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeDeliveryStream` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/firehose/describe-delivery-stream.html)
- [실제 기록 · 실습 15 · 접수한 사진 로그가 S3에도 도착했을까?]({{< relref "lab-15-firehose-archive.md" >}})
