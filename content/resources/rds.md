---
title: "RDS"
linkTitle: "데이터 · 공식표 061"
description: "앱을 관계형 데이터베이스에 연결하기 전에 어떤 DB 인스턴스가 준비됐고 어느 주소로 접속해야 하는지 봅니다."
role: "data"
api: "DescribeDBInstances"
keywordsText: "데이터 실습 계정에 식별자가 orders-db인 독립 PostgreSQL 인스턴스 하나를 준비합니다. 예시 크기는 db.t3.micro, 할당 용량은 20GiB입니다. DescribeDBInstances에 DBInstanceIdentifier=orders-db를 넣습니다. DBInstances에서 DBInstanceStatus가 creating이면 기다리고 available이면 Endpoint의 Address와 Port를 읽습니다. 주문 API의 연결 설정에 반환된 주소와 포트를 넣고 실제 엔진에서 SELECT 1을 실행해 연결을 확인합니다. RDS 모의 모드는 인스턴스 정보만 만들므로 available만 보고 SQL 준비가 끝났다고 판단하지 않습니다. "
weight: 61
url: /resources/rds.html
---

## 최소 구성 {#setup}

실습 계정에 식별자가 orders-db인 독립 PostgreSQL 인스턴스 하나를 준비합니다. 예시 크기는 db.t3.micro, 할당 용량은 20GiB입니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeDBInstances`에 DBInstanceIdentifier=orders-db를 넣습니다. DBInstances에서 DBInstanceStatus가 creating이면 기다리고 available이면 Endpoint의 Address와 Port를 읽습니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws rds describe-db-instances --query "DBInstances[].DBInstanceIdentifier"
```

## 응용과 연계 {#apply}

주문 API의 연결 설정에 반환된 주소와 포트를 넣고 실제 엔진에서 SELECT 1을 실행해 연결을 확인합니다. RDS 모의 모드는 인스턴스 정보만 만들므로 available만 보고 SQL 준비가 끝났다고 판단하지 않습니다.

함께 읽기: [ElastiCache]({{< relref "resources/elasticache.md" >}}) · [MemoryDB]({{< relref "resources/memorydb.md" >}}) · [Aurora DSQL]({{< relref "resources/aurora-dsql.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/rds.md) — 공식 지원표 61번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeDBInstances` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/rds/describe-db-instances.html)
- [실제 기록 · 실습 65 · RDS용 서브넷 두 개가 정말 두 AZ에 걸쳐 있을까?]({{< relref "lab-65-rds-subnet-coverage.md" >}})
