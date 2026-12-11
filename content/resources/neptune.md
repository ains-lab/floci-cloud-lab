---
title: "Neptune"
linkTitle: "데이터 · 공식표 070"
description: "사람과 상품처럼 서로 연결된 항목을 따라가며 찾을 때 관계를 저장한 그래프 데이터베이스에 연결합니다."
role: "data"
api: "DescribeDBClusters"
keywordsText: "데이터 엔진이 neptune이고 식별자가 catalog-graph인 클러스터 하나를 만듭니다. 그래프를 실제로 읽으려면 Docker에서 기본 Gremlin 서버가 실행돼야 합니다. DescribeDBClusters에 DBClusterIdentifier=catalog-graph를 넣습니다. DBClusters에서 Engine이 neptune인지 보고 Endpoint와 Port를 읽습니다. 포트는 기본값을 추측하지 말고 응답 값을 사용합니다. 추천 앱의 Gremlin 클라이언트를 그 주소와 포트에 연결합니다. 예시 고객과 상품 사이에 구매 관계를 저장한 뒤 고객 ID에서 출발해 같은 상품 ID가 나오는지 봅니다. Docker가 없으면 available 상태도 그래프 응답을 보장하지 않습니다. "
weight: 70
url: /resources/neptune.html
---

## 최소 구성 {#setup}

엔진이 neptune이고 식별자가 catalog-graph인 클러스터 하나를 만듭니다. 그래프를 실제로 읽으려면 Docker에서 기본 Gremlin 서버가 실행돼야 합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeDBClusters`에 DBClusterIdentifier=catalog-graph를 넣습니다. DBClusters에서 Engine이 neptune인지 보고 Endpoint와 Port를 읽습니다. 포트는 기본값을 추측하지 말고 응답 값을 사용합니다.

## 응용과 연계 {#apply}

추천 앱의 Gremlin 클라이언트를 그 주소와 포트에 연결합니다. 예시 고객과 상품 사이에 구매 관계를 저장한 뒤 고객 ID에서 출발해 같은 상품 ID가 나오는지 봅니다. Docker가 없으면 available 상태도 그래프 응답을 보장하지 않습니다.

함께 읽기: [DocumentDB]({{< relref "resources/documentdb.md" >}}) · [RDS]({{< relref "resources/rds.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/neptune.md) — 공식 지원표 70번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeDBClusters` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/neptune/describe-db-clusters.html)
