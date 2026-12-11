---
title: "Redshift"
linkTitle: "데이터 · 공식표 074"
description: "여러 달의 매출처럼 많은 데이터를 묶어 분석할 때 보고서 도구가 연결할 데이터 웨어하우스의 위치를 확인합니다."
role: "data"
api: "DescribeClusters"
keywordsText: "데이터 식별자가 sales-wh이고 노드 유형이 dc2.large인 단일 노드 Redshift 클러스터를 준비합니다. 실제 SQL 연결 시험에는 클러스터 뒤의 PostgreSQL 컨테이너가 필요합니다. DescribeClusters에 ClusterIdentifier=sales-wh를 넣습니다. Clusters에서 식별자가 같은 항목의 ClusterStatus와 Endpoint.Address, Endpoint.Port를 읽습니다. 포트는 고정된 번호가 아니라 이 클러스터에 배정된 값입니다. 매출 보고서의 JDBC 연결에 반환된 주소·포트와 분석 DB 이름을 넣습니다. 예제 매출표에서 특정 월의 합계를 읽고 원본과 대조합니다. 로컬 PostgreSQL에서 값이 맞더라도 실제 Redshift의 분산 처리 성능까지 검증한 것은 아닙니다. "
weight: 74
url: /resources/redshift.html
---

## 최소 구성 {#setup}

식별자가 sales-wh이고 노드 유형이 dc2.large인 단일 노드 Redshift 클러스터를 준비합니다. 실제 SQL 연결 시험에는 클러스터 뒤의 PostgreSQL 컨테이너가 필요합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeClusters`에 ClusterIdentifier=sales-wh를 넣습니다. Clusters에서 식별자가 같은 항목의 ClusterStatus와 Endpoint.Address, Endpoint.Port를 읽습니다. 포트는 고정된 번호가 아니라 이 클러스터에 배정된 값입니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws redshift describe-clusters --query "Clusters[].ClusterIdentifier"
```

## 응용과 연계 {#apply}

매출 보고서의 JDBC 연결에 반환된 주소·포트와 분석 DB 이름을 넣습니다. 예제 매출표에서 특정 월의 합계를 읽고 원본과 대조합니다. 로컬 PostgreSQL에서 값이 맞더라도 실제 Redshift의 분산 처리 성능까지 검증한 것은 아닙니다.

함께 읽기: [QuickSight]({{< relref "resources/quicksight.md" >}}) · [Athena]({{< relref "resources/athena.md" >}}) · [Redshift Data API]({{< relref "resources/redshift-data-api.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/redshift.md) — 공식 지원표 74번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeClusters` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/redshift/describe-clusters.html)
