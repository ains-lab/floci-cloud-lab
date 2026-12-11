---
title: "QuickSight"
linkTitle: "데이터 · 공식표 073"
description: "사내 보고서 화면이 올바른 대시보드를 가리키는지 점검할 때 게시된 이름과 버전을 조회합니다."
role: "data"
api: "DescribeDashboard"
keywordsText: "데이터 실습 계정의 QuickSight에 데이터 세트 하나와 이를 참조하는 대시보드 정의를 준비합니다. 대시보드 ID는 sales-overview로 정하고 같은 계정·리전에서 생성합니다. DescribeDashboard에 호출 계정의 12자리 AwsAccountId와 DashboardId=sales-overview를 넣습니다. Dashboard.Name과 Dashboard.Version.VersionNumber를 읽어 어떤 보고서의 어느 게시 버전인지 구분합니다. 사내 포털의 매출 보고서 메뉴에 저장한 대시보드 ID를 조회 결과와 대조합니다. 독자에게 직접 공유한 뒤 포털에서 열었을 때 제목을 확인합니다. Floci는 SQL 실행, S3 데이터 읽기, 실제 차트 그리기까지 하지는 않습니다. "
weight: 73
url: /resources/quicksight.html
---

## 최소 구성 {#setup}

실습 계정의 QuickSight에 데이터 세트 하나와 이를 참조하는 대시보드 정의를 준비합니다. 대시보드 ID는 sales-overview로 정하고 같은 계정·리전에서 생성합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeDashboard`에 호출 계정의 12자리 AwsAccountId와 DashboardId=sales-overview를 넣습니다. Dashboard.Name과 Dashboard.Version.VersionNumber를 읽어 어떤 보고서의 어느 게시 버전인지 구분합니다.

## 응용과 연계 {#apply}

사내 포털의 매출 보고서 메뉴에 저장한 대시보드 ID를 조회 결과와 대조합니다. 독자에게 직접 공유한 뒤 포털에서 열었을 때 제목을 확인합니다. Floci는 SQL 실행, S3 데이터 읽기, 실제 차트 그리기까지 하지는 않습니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [Athena]({{< relref "resources/athena.md" >}}) · [Redshift]({{< relref "resources/redshift.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/quicksight.md) — 공식 지원표 73번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeDashboard` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/quicksight/describe-dashboard.html)
