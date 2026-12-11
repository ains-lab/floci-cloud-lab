---
title: "Redshift Serverless"
linkTitle: "데이터 · 공식표 076"
description: "분석용 서버 대수를 직접 정하지 않고 SQL을 실행할 환경을 만들 때 씁니다."
role: "data"
api: "GetWorkgroup"
keywordsText: "데이터 데이터와 사용자를 담는 네임스페이스와 접속·컴퓨팅 설정을 담는 작업 그룹을 연결합니다. GetWorkgroup에 작업 그룹 이름을 주고 workgroup.namespaceName과 status를 읽습니다. 조회는 SQL 실행 시험이 아닙니다. Redshift Data API에 같은 작업 그룹 이름과 데이터베이스를 지정해 질의를 제출합니다. 제출 ID로 완료 여부와 결과를 별도로 확인합니다. "
weight: 76
url: /resources/redshift-serverless.html
---

## 최소 구성 {#setup}

데이터와 사용자를 담는 네임스페이스와 접속·컴퓨팅 설정을 담는 작업 그룹을 연결합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetWorkgroup`에 작업 그룹 이름을 주고 `workgroup.namespaceName`과 `status`를 읽습니다. 조회는 SQL 실행 시험이 아닙니다.

## 응용과 연계 {#apply}

Redshift Data API에 같은 작업 그룹 이름과 데이터베이스를 지정해 질의를 제출합니다. 제출 ID로 완료 여부와 결과를 별도로 확인합니다.

함께 읽기: [Redshift Data API]({{< relref "resources/redshift-data-api.md" >}}) · [Redshift]({{< relref "resources/redshift.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/redshift-serverless.md) — 공식 지원표 76번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetWorkgroup` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/redshift-serverless/get-workgroup.html)
