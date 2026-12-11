---
title: "ElastiCache"
linkTitle: "데이터 · 공식표 058"
description: "자주 찾는 값을 빠르게 읽으려고 여러 캐시 노드에 나눠 저장할 때 앱이 연결할 주소를 찾습니다."
role: "data"
api: "DescribeReplicationGroups"
keywordsText: "데이터 Valkey 복제 그룹 cart-cache를 설명과 함께 만들고 default.valkey8.cluster.on 설정으로 데이터를 나눠 담을 노드 그룹 두 개를 둡니다. 값을 읽고 쓸 때는 실행 중인 캐시 컨테이너가 필요합니다. DescribeReplicationGroups에 ReplicationGroupId=cart-cache를 넣습니다. ReplicationGroups에서 해당 그룹의 ConfigurationEndpoint.Address와 Port를 읽습니다. 클러스터를 지원하는 클라이언트가 처음 접속할 주소입니다. 장바구니 API의 Valkey 클라이언트에 이 주소와 포트를 넘깁니다. 실제 엔진에서 키 cart:demo에 담은 상품 번호를 같은 키로 다시 읽어야 저장을 확인할 수 있습니다. 주소 조회만으로는 부족합니다. "
weight: 58
url: /resources/elasticache.html
---

## 최소 구성 {#setup}

Valkey 복제 그룹 cart-cache를 설명과 함께 만들고 default.valkey8.cluster.on 설정으로 데이터를 나눠 담을 노드 그룹 두 개를 둡니다. 값을 읽고 쓸 때는 실행 중인 캐시 컨테이너가 필요합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeReplicationGroups`에 ReplicationGroupId=cart-cache를 넣습니다. ReplicationGroups에서 해당 그룹의 ConfigurationEndpoint.Address와 Port를 읽습니다. 클러스터를 지원하는 클라이언트가 처음 접속할 주소입니다.

## 응용과 연계 {#apply}

장바구니 API의 Valkey 클라이언트에 이 주소와 포트를 넘깁니다. 실제 엔진에서 키 cart:demo에 담은 상품 번호를 같은 키로 다시 읽어야 저장을 확인할 수 있습니다. 주소 조회만으로는 부족합니다.

함께 읽기: [MemoryDB]({{< relref "resources/memorydb.md" >}}) · [RDS]({{< relref "resources/rds.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/elasticache.md) — 공식 지원표 58번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeReplicationGroups` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/elasticache/describe-replication-groups.html)
