---
title: "DMS"
linkTitle: "데이터 · 공식표 072"
description: "데이터베이스를 옮기기 전에 어디서 읽고 어디에 쓸지 구분하려고 원본과 대상의 접속 설정을 확인합니다."
role: "data"
api: "DescribeEndpoints"
keywordsText: "데이터 이전 계획에 맞춰 DMS에 원본 엔드포인트 orders-old(유형 source, 엔진 mysql)와 대상 엔드포인트 orders-new(유형 target, 엔진 postgres)를 등록합니다. 설정 조회에는 복제 인스턴스가 필요 없습니다. DescribeEndpoints에 이름이 endpoint-id이고 값이 [orders-old, orders-new]인 필터를 넣습니다. Endpoints에서 EndpointIdentifier와 EngineName을 맞추고 EndpointType이 각각 SOURCE와 TARGET인지 봅니다. DMS 복제 작업을 정의할 때 원본의 EndpointArn은 SourceEndpointArn에, 대상의 EndpointArn은 TargetEndpointArn에 넘깁니다. Floci는 작업 설정만 관리하므로 실제 이전은 원본과 대상의 행을 따로 대조해야 합니다. "
weight: 72
url: /resources/dms.html
---

## 최소 구성 {#setup}

이전 계획에 맞춰 DMS에 원본 엔드포인트 orders-old(유형 source, 엔진 mysql)와 대상 엔드포인트 orders-new(유형 target, 엔진 postgres)를 등록합니다. 설정 조회에는 복제 인스턴스가 필요 없습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeEndpoints`에 이름이 endpoint-id이고 값이 [orders-old, orders-new]인 필터를 넣습니다. Endpoints에서 EndpointIdentifier와 EngineName을 맞추고 EndpointType이 각각 SOURCE와 TARGET인지 봅니다.

## 응용과 연계 {#apply}

DMS 복제 작업을 정의할 때 원본의 EndpointArn은 SourceEndpointArn에, 대상의 EndpointArn은 TargetEndpointArn에 넘깁니다. Floci는 작업 설정만 관리하므로 실제 이전은 원본과 대상의 행을 따로 대조해야 합니다.

함께 읽기: [RDS]({{< relref "resources/rds.md" >}}) · [S3]({{< relref "resources/s3.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/dms.md) — 공식 지원표 72번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeEndpoints` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/dms/describe-endpoints.html)
