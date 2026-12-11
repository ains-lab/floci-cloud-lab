---
title: "S3 Tables"
linkTitle: "데이터 · 공식표 006"
description: "여러 데이터 파일을 개별 객체가 아니라 표와 스키마 단위로 관리할 때 씁니다."
role: "data"
api: "GetTable"
keywordsText: "데이터 일반 버킷 대신 테이블 버킷을 만들고, 네임스페이스와 그 안의 테이블 이름을 정합니다. GetTable에 테이블 버킷 ARN, 네임스페이스, 이름을 넣어 warehouseLocation을 읽습니다. 이 주소가 조회됐다는 것과 행을 읽은 것은 다릅니다. Iceberg를 읽을 수 있는 분석 엔진에서 같은 테이블을 선택합니다. 테이블이 가리키는 위치와 스키마를 확인한 뒤 매출 행을 집계합니다. "
weight: 6
url: /resources/s3-tables.html
---

## 최소 구성 {#setup}

일반 버킷 대신 테이블 버킷을 만들고, 네임스페이스와 그 안의 테이블 이름을 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetTable`에 테이블 버킷 ARN, 네임스페이스, 이름을 넣어 `warehouseLocation`을 읽습니다. 이 주소가 조회됐다는 것과 행을 읽은 것은 다릅니다.

## 응용과 연계 {#apply}

Iceberg를 읽을 수 있는 분석 엔진에서 같은 테이블을 선택합니다. 테이블이 가리키는 위치와 스키마를 확인한 뒤 매출 행을 집계합니다.

함께 읽기: [Glue]({{< relref "resources/glue.md" >}}) · [Athena]({{< relref "resources/athena.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/s3tables.md) — 공식 지원표 6번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetTable` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/s3tables/get-table.html)
