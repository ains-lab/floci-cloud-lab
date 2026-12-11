---
title: "Aurora DSQL"
linkTitle: "데이터 · 공식표 060"
description: "여러 곳에서 들어오는 거래를 SQL로 처리하는 앱을 준비할 때 Aurora DSQL 클러스터의 상태와 접속 주소를 확인합니다."
role: "data"
api: "GetCluster"
keywordsText: "데이터 실습 리전에 단일 리전 클러스터 하나를 만들고 생성 응답의 identifier를 보관합니다. 상태 조회만 할 때는 모의 모드를 써도 되지만 SQL에는 PostgreSQL 백엔드가 필요합니다. GetCluster의 identifier에 방금 받은 클러스터 ID를 넣습니다. status가 CREATING이면 준비 중입니다. ACTIVE이면 endpoint를 읽어 앱이 연결할 호스트를 확인합니다. 예약 API의 PostgreSQL 드라이버에 해당 호스트와 포트 5432를 지정하고 TLS로 연결해 간단한 읽기 쿼리를 시험합니다. 모의 모드는 DB 없이도 ACTIVE를 반환하며, 실제 엔진을 쓰더라도 Floci가 리전 간 데이터를 복제하지는 않습니다. "
weight: 60
url: /resources/aurora-dsql.html
---

## 최소 구성 {#setup}

실습 리전에 단일 리전 클러스터 하나를 만들고 생성 응답의 identifier를 보관합니다. 상태 조회만 할 때는 모의 모드를 써도 되지만 SQL에는 PostgreSQL 백엔드가 필요합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetCluster`의 identifier에 방금 받은 클러스터 ID를 넣습니다. status가 CREATING이면 준비 중입니다. ACTIVE이면 endpoint를 읽어 앱이 연결할 호스트를 확인합니다.

## 응용과 연계 {#apply}

예약 API의 PostgreSQL 드라이버에 해당 호스트와 포트 5432를 지정하고 TLS로 연결해 간단한 읽기 쿼리를 시험합니다. 모의 모드는 DB 없이도 ACTIVE를 반환하며, 실제 엔진을 쓰더라도 Floci가 리전 간 데이터를 복제하지는 않습니다.

함께 읽기: [RDS]({{< relref "resources/rds.md" >}}) · [RDS Data API]({{< relref "resources/rds-data-api.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/dsql.md) — 공식 지원표 60번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetCluster` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/dsql/get-cluster.html)
