---
title: "MemoryDB"
linkTitle: "데이터 · 공식표 059"
description: "실시간 순위처럼 바로 갱신하고 읽어야 하는 데이터를 메모리에 보관할 때 앱이 쓸 데이터베이스 주소를 찾습니다."
role: "data"
api: "DescribeClusters"
keywordsText: "데이터 이름이 scores이고 노드 유형이 db.t4g.small인 MemoryDB 클러스터 하나를 준비합니다. 격리된 로컬 예제에서는 기본 접근 목록 open-access를 쓸 수 있습니다. DescribeClusters에 ClusterName=scores를 넣습니다. Clusters에서 해당 이름을 찾고 ClusterEndpoint의 Address와 Port를 읽습니다. 모의 모드에서도 주소가 나오지만 그 뒤에서 Redis 서버가 실행되지는 않습니다. 실제 엔진을 켠 환경에서 점수판 앱의 Redis 클라이언트를 그 주소에 연결합니다. 실습 선수 demo의 점수를 기록한 뒤 같은 선수를 다시 조회해 값이 일치하는지 봅니다. "
weight: 59
url: /resources/memorydb.html
---

## 최소 구성 {#setup}

이름이 scores이고 노드 유형이 db.t4g.small인 MemoryDB 클러스터 하나를 준비합니다. 격리된 로컬 예제에서는 기본 접근 목록 open-access를 쓸 수 있습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeClusters`에 ClusterName=scores를 넣습니다. Clusters에서 해당 이름을 찾고 ClusterEndpoint의 Address와 Port를 읽습니다. 모의 모드에서도 주소가 나오지만 그 뒤에서 Redis 서버가 실행되지는 않습니다.

## 응용과 연계 {#apply}

실제 엔진을 켠 환경에서 점수판 앱의 Redis 클라이언트를 그 주소에 연결합니다. 실습 선수 demo의 점수를 기록한 뒤 같은 선수를 다시 조회해 값이 일치하는지 봅니다.

함께 읽기: [ElastiCache]({{< relref "resources/elasticache.md" >}}) · [RDS]({{< relref "resources/rds.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/memorydb.md) — 공식 지원표 59번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeClusters` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/memorydb/describe-clusters.html)
