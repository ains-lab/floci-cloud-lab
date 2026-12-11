---
title: "Glue"
linkTitle: "데이터 · 공식표 068"
description: "분석 도구가 파일을 표처럼 읽을 수 있도록 열 이름과 데이터 형식, 파일 위치를 목록에 등록합니다."
role: "data"
api: "GetTable"
keywordsText: "데이터 Glue 카탈로그에 sales 데이터베이스와 orders 테이블을 만듭니다. 열 order_id의 형식은 string, 저장 위치는 s3://lab-sales/orders/로 등록합니다. 정의만 읽는 데는 데이터 파일이 필요 없습니다. GetTable에 DatabaseName=sales와 Name=orders를 넣습니다. Table.StorageDescriptor의 Columns에서 order_id와 형식을 찾고 Location에서 파일 경로를 읽습니다. 응답에는 주문 데이터 자체가 들어 있지 않습니다. Athena에서 주문을 조회하기 전에 Location의 버킷과 접두사가 실제 S3 파일 위치인지, 파일의 주문 번호 열이 카탈로그의 order_id 정의와 맞는지 비교합니다. "
weight: 68
url: /resources/glue.html
---

## 최소 구성 {#setup}

Glue 카탈로그에 sales 데이터베이스와 orders 테이블을 만듭니다. 열 order_id의 형식은 string, 저장 위치는 s3://lab-sales/orders/로 등록합니다. 정의만 읽는 데는 데이터 파일이 필요 없습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetTable`에 DatabaseName=sales와 Name=orders를 넣습니다. Table.StorageDescriptor의 Columns에서 order_id와 형식을 찾고 Location에서 파일 경로를 읽습니다. 응답에는 주문 데이터 자체가 들어 있지 않습니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws glue get-databases --query "DatabaseList[].Name"
```

## 응용과 연계 {#apply}

Athena에서 주문을 조회하기 전에 Location의 버킷과 접두사가 실제 S3 파일 위치인지, 파일의 주문 번호 열이 카탈로그의 order_id 정의와 맞는지 비교합니다.

함께 읽기: [Athena]({{< relref "resources/athena.md" >}}) · [S3]({{< relref "resources/s3.md" >}}) · [S3 Tables]({{< relref "resources/s3-tables.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/glue.md) — 공식 지원표 68번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetTable` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/glue/get-table.html)
