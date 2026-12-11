---
title: "Redshift Data API"
linkTitle: "데이터 · 공식표 075"
description: "오래 걸리는 분석 SQL을 보낸 앱이 연결을 붙들고 기다리지 않고 나중에 성공 여부와 결과를 확인할 때 씁니다."
role: "data"
api: "DescribeStatement"
keywordsText: "데이터 실제 엔진이 실행 중인 로컬 Redshift 클러스터 sales-wh와 dev 데이터베이스를 준비합니다. 접근 가능한 DB 사용자로 ExecuteStatement에 SELECT 1 AS probe를 제출하고 응답의 Id를 보관합니다. DescribeStatement의 Id에 방금 SELECT를 제출해 받은 ID를 넣습니다. Status가 SUBMITTED나 STARTED면 다시 조회하고, FINISHED이면 완료입니다. FAILED이면 Error를 읽고 ABORTED이면 취소된 요청으로 처리합니다. Step Functions에서 제출 단계가 받은 Id를 대기 단계와 조회 단계에 그대로 넘깁니다. FINISHED이고 HasResultSet이 참일 때만 GetStatementResult로 같은 Id의 Records를 읽고 첫 행의 값이 1인지 확인합니다. "
weight: 75
url: /resources/redshift-data-api.html
---

## 최소 구성 {#setup}

실제 엔진이 실행 중인 로컬 Redshift 클러스터 sales-wh와 dev 데이터베이스를 준비합니다. 접근 가능한 DB 사용자로 `ExecuteStatement`에 SELECT 1 AS probe를 제출하고 응답의 Id를 보관합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeStatement`의 Id에 방금 SELECT를 제출해 받은 ID를 넣습니다. Status가 SUBMITTED나 STARTED면 다시 조회하고, FINISHED이면 완료입니다. FAILED이면 Error를 읽고 ABORTED이면 취소된 요청으로 처리합니다.

## 응용과 연계 {#apply}

Step Functions에서 제출 단계가 받은 Id를 대기 단계와 조회 단계에 그대로 넘깁니다. FINISHED이고 HasResultSet이 참일 때만 `GetStatementResult`로 같은 Id의 Records를 읽고 첫 행의 값이 1인지 확인합니다.

함께 읽기: [Step Functions]({{< relref "resources/step-functions.md" >}}) · [Redshift]({{< relref "resources/redshift.md" >}}) · [Redshift Serverless]({{< relref "resources/redshift-serverless.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/redshift-data.md) — 공식 지원표 75번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeStatement` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/redshift-data/describe-statement.html)
