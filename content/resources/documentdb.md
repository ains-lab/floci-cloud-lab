---
title: "DocumentDB"
linkTitle: "데이터 · 공식표 071"
description: "상품마다 속성이 달라 표의 열을 미리 고정하기 어려울 때 상품 한 건을 문서 하나로 저장하고 조회합니다."
role: "data"
api: "DescribeDBClusters"
keywordsText: "데이터 식별자가 product-docs이고 엔진이 docdb인 클러스터 하나를 준비합니다. 문서를 쓰고 읽는 예제에는 모의 모드가 아닌 실제 MongoDB 컨테이너가 필요합니다. DescribeDBClusters에 DBClusterIdentifier=product-docs를 넣습니다. DBClusters에서 Engine이 docdb인지 확인하고 Endpoint와 Port를 읽습니다. 모의 모드에서 받은 주소는 실제 서버 주소로 쓸 수 없습니다. 상품 API의 MongoDB 드라이버에 반환된 호스트와 포트를 넘깁니다. products 컬렉션에 상품 번호 P17과 색상을 저장하고 같은 번호로 조회해 색상이 보존됐는지 대조합니다. "
weight: 71
url: /resources/documentdb.html
---

## 최소 구성 {#setup}

식별자가 product-docs이고 엔진이 docdb인 클러스터 하나를 준비합니다. 문서를 쓰고 읽는 예제에는 모의 모드가 아닌 실제 MongoDB 컨테이너가 필요합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeDBClusters`에 DBClusterIdentifier=product-docs를 넣습니다. DBClusters에서 Engine이 docdb인지 확인하고 Endpoint와 Port를 읽습니다. 모의 모드에서 받은 주소는 실제 서버 주소로 쓸 수 없습니다.

## 응용과 연계 {#apply}

상품 API의 MongoDB 드라이버에 반환된 호스트와 포트를 넘깁니다. products 컬렉션에 상품 번호 P17과 색상을 저장하고 같은 번호로 조회해 색상이 보존됐는지 대조합니다.

함께 읽기: [Neptune]({{< relref "resources/neptune.md" >}}) · [RDS]({{< relref "resources/rds.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/docdb.md) — 공식 지원표 71번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeDBClusters` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/docdb/describe-db-clusters.html)
