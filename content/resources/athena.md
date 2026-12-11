---
title: "Athena"
linkTitle: "데이터 · 공식표 067"
description: "자주 쓰는 분석 질문의 SQL을 이름으로 저장해 두면 보고서를 만들 때마다 같은 문장을 다시 작성할 필요가 없습니다."
role: "data"
api: "GetNamedQuery"
keywordsText: "데이터 기본 작업 그룹 primary에 데이터베이스 이름 sales, 질의 이름 order-count, SQL 문장 SELECT COUNT(*) FROM orders를 저장하고 NamedQueryId를 기록합니다. 저장만 할 때는 테이블이 없어도 됩니다. GetNamedQuery에 order-count를 만들 때 받은 NamedQueryId를 넣습니다. NamedQuery의 Database와 QueryString을 읽으면 어느 데이터베이스를 대상으로 어떤 SQL을 저장했는지 알 수 있습니다. 주문 건수가 반환되는 것은 아닙니다. 보고서 앱에서 실제 건수가 필요하면 Glue 카탈로그의 sales.orders와 원본 데이터를 준비하고, 저장한 SQL과 데이터베이스 이름을 Athena의 StartQueryExecution에 넘깁니다. 저장 질의 ID와 별개로 실행 ID를 추적합니다. "
weight: 67
url: /resources/athena.html
---

## 최소 구성 {#setup}

기본 작업 그룹 primary에 데이터베이스 이름 sales, 질의 이름 order-count, SQL 문장 SELECT COUNT(*) FROM orders를 저장하고 NamedQueryId를 기록합니다. 저장만 할 때는 테이블이 없어도 됩니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetNamedQuery`에 order-count를 만들 때 받은 NamedQueryId를 넣습니다. NamedQuery의 Database와 QueryString을 읽으면 어느 데이터베이스를 대상으로 어떤 SQL을 저장했는지 알 수 있습니다. 주문 건수가 반환되는 것은 아닙니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws athena list-named-queries --query NamedQueryIds
```

## 응용과 연계 {#apply}

보고서 앱에서 실제 건수가 필요하면 Glue 카탈로그의 sales.orders와 원본 데이터를 준비하고, 저장한 SQL과 데이터베이스 이름을 Athena의 `StartQueryExecution`에 넘깁니다. 저장 질의 ID와 별개로 실행 ID를 추적합니다.

함께 읽기: [Glue]({{< relref "resources/glue.md" >}}) · [S3 Tables]({{< relref "resources/s3-tables.md" >}}) · [Lake Formation]({{< relref "resources/lake-formation.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/athena.md) — 공식 지원표 67번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetNamedQuery` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/athena/get-named-query.html)
- [실제 기록 · 실습 68 · Athena 쿼리 한 건의 스캔 상한 설정하기]({{< relref "lab-68-athena-scan-cap.md" >}})
