---
title: "Lake Formation"
linkTitle: "신원·권한 · 공식표 069"
description: "분석용 테이블을 누가 읽을 수 있게 했는지 확인할 때 역할별로 부여한 권한을 살펴봅니다."
role: "protect"
api: "ListPermissions"
keywordsText: "신원·권한 Glue 카탈로그에 sales.orders 테이블을 준비하고 Lake Formation에서 보고서용 IAM 역할에 이 테이블의 SELECT 권한을 한 건 부여합니다. ListPermissions를 실습 계정에서 빈 요청으로 호출합니다. PrincipalResourcePermissions 중 Principal이 보고서 역할이고 Resource.Table이 sales.orders인 항목을 골라 Permissions에 SELECT가 있는지 봅니다. Floci는 호출자가 볼 항목만 엄격히 걸러 주지 않습니다. Redshift Spectrum에서 적용 여부까지 시험하려면 로컬 권한 검사를 켜고 테이블 권한 관리를 Lake Formation에 맡깁니다. 외부 스키마의 역할 ARN을 권한을 받은 역할과 맞춘 뒤 해당 외부 테이블을 직접 조회합니다. "
weight: 69
url: /resources/lake-formation.html
---

## 최소 구성 {#setup}

Glue 카탈로그에 sales.orders 테이블을 준비하고 Lake Formation에서 보고서용 IAM 역할에 이 테이블의 SELECT 권한을 한 건 부여합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListPermissions`를 실습 계정에서 빈 요청으로 호출합니다. PrincipalResourcePermissions 중 Principal이 보고서 역할이고 Resource.Table이 sales.orders인 항목을 골라 Permissions에 SELECT가 있는지 봅니다. Floci는 호출자가 볼 항목만 엄격히 걸러 주지 않습니다.

## 응용과 연계 {#apply}

Redshift Spectrum에서 적용 여부까지 시험하려면 로컬 권한 검사를 켜고 테이블 권한 관리를 Lake Formation에 맡깁니다. 외부 스키마의 역할 ARN을 권한을 받은 역할과 맞춘 뒤 해당 외부 테이블을 직접 조회합니다.

함께 읽기: [Redshift]({{< relref "resources/redshift.md" >}}) · [Athena]({{< relref "resources/athena.md" >}}) · [Glue]({{< relref "resources/glue.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/lakeformation.md) — 공식 지원표 69번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `ListPermissions` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/lakeformation/list-permissions.html)
