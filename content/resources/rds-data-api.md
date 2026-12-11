---
title: "RDS Data API"
linkTitle: "데이터 · 공식표 062"
description: "함수에서 데이터베이스 연결을 직접 열지 않고 HTTP 요청 한 번으로 SQL을 실행하고 결과 행을 읽을 때 씁니다."
role: "data"
api: "ExecuteStatement"
keywordsText: "데이터 실제로 실행 중인 로컬 Aurora MySQL 클러스터와 그 안의 app 데이터베이스, 해당 DB 접속 정보가 등록된 Secrets Manager 항목을 준비합니다. 요청에는 클러스터와 보관 항목의 ARN만 사용합니다. ExecuteStatement에 resourceArn과 secretArn, database=app, sql=SELECT 1 AS probe, includeResultMetadata=true를 넣습니다. 성공하면 columnMetadata에서 probe 열을 찾고 records 첫 행의 정수 값이 1인지 확인합니다. 주문 조회 Lambda가 같은 두 ARN을 사용하고 주문 ID는 SQL 문자열에 붙이지 않고 parameters로 넘기도록 합니다. 응답의 records에서 주문을 찾습니다. 관리 정보만 있는 RDS 모의 모드로는 이 확인을 할 수 없습니다. "
weight: 62
url: /resources/rds-data-api.html
---

## 최소 구성 {#setup}

실제로 실행 중인 로컬 Aurora MySQL 클러스터와 그 안의 app 데이터베이스, 해당 DB 접속 정보가 등록된 Secrets Manager 항목을 준비합니다. 요청에는 클러스터와 보관 항목의 ARN만 사용합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ExecuteStatement`에 resourceArn과 secretArn, database=app, sql=SELECT 1 AS probe, includeResultMetadata=true를 넣습니다. 성공하면 columnMetadata에서 probe 열을 찾고 records 첫 행의 정수 값이 1인지 확인합니다.

## 응용과 연계 {#apply}

주문 조회 Lambda가 같은 두 ARN을 사용하고 주문 ID는 SQL 문자열에 붙이지 않고 parameters로 넘기도록 합니다. 응답의 records에서 주문을 찾습니다. 관리 정보만 있는 RDS 모의 모드로는 이 확인을 할 수 없습니다.

함께 읽기: [Lambda]({{< relref "resources/lambda.md" >}}) · [RDS]({{< relref "resources/rds.md" >}}) · [Aurora DSQL]({{< relref "resources/aurora-dsql.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/rds-data.md) — 공식 지원표 62번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `ExecuteStatement` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/rds-data/execute-statement.html)
