---
title: "실습 65 · RDS용 서브넷 두 개가 정말 두 AZ에 걸쳐 있을까?"
description: "주소 대역이 다른 두 서브넷도 한 AZ에 있을 수 있습니다. DB 인스턴스 없이 RDS 서브넷 그룹의 구성원과 EC2가 기록한 위치를 대조합니다."
weight: 65
url: /lab-65-rds-subnet-coverage.html
---

주소 대역이 다른 두 서브넷도 한 AZ에 있을 수 있습니다. DB 인스턴스 없이 RDS 서브넷 그룹의 구성원과 EC2가 기록한 위치를 대조합니다.

## 설계 선택과 호출 흐름 {#flow}

**SAA-C03 영역 2 · 복원력 있는 아키텍처 설계 / 과제 2.2 · 고가용성 또는 내결함성 아키텍처 설계**

**자체 연습문제 (5개 중 2개 선택).** 보건 예약 서비스가 일반 리전에서 RDS Multi-AZ DB 인스턴스 배포를 준비한다. 오늘 승인된 작업은 DB 서브넷 그룹을 정하는 것뿐이다. DB를 시작하거나 방화벽을 바꾸지 않고, 어느 두 기준으로 후보를 골라야 할까?

- A. 그룹에 넣을 서브넷은 모두 같은 VPC에 속해야 한다.
- B. 서브넷 CIDR이 서로 다르면 두 서브넷이 같은 AZ에 있어도 충분하다.
- C. 그룹에 넣을 서브넷들이 서로 다른 AZ를 적어도 두 곳 포함해야 한다.
- D. 두 서브넷 모두 인터넷 게이트웨이를 향한 기본 경로가 있어야 한다.
- E. 두 AZ를 확보하려면 DB 포트의 수신 규칙을 두 개 만들어야 한다.

**정답: A, C.** 서브넷 그룹은 한 VPC 안에서 RDS가 배치에 쓸 수 있는 서브넷의 집합이다. B의 CIDR은 주소 범위이지 장애가 영향을 미치는 위치가 아니다. D의 인터넷 경로는 DB 서브넷 그룹의 AZ 요건이 아니다. E의 수신 규칙은 접속 허용 범위를 정할 뿐 배치 후보를 늘리지 않는다.

**실습 절차와 판정:** 새 VPC에 서브넷 세 개를 만든다. EC2에서 ID와 VPC, AZ를 다시 읽으면 첫째와 둘째는 CIDR은 달라도 `us-east-1a`에 있다. 이 둘은 비교 대상으로만 쓰고 RDS에는 제출하지 않는다. 첫째와 셋째로 그룹을 만들고 `DescribeDBSubnetGroups`의 `SubnetIdentifier` 집합이 선택한 두 ID와 같은지 검사한다. 이 ID를 EC2 조회값과 연결했을 때 AZ 집합이 `{us-east-1a, us-east-1b}`여야 한다. 후보와 등록 결과 모두 서브넷 수는 2지만 AZ 수는 1과 2다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/65-rds-subnet-coverage.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 65-rds-subnet-coverage.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/65-rds-subnet-coverage.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/65-rds-subnet-coverage.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 22:03:35 KST] GET /_floci/health
RESULT: candidate pair AZs = ['us-east-1a'] ; RDS member AZs via EC2 = ['us-east-1a', 'us-east-1b']
PASS: both pairs contain two subnets in one VPC; only the saved pair covers two AZs
observed: DBSubnetGroupNotFoundFault
CLEAN: DB subnet group, three subnets and VPC absent
```

## 결과 읽기와 정리 {#cleanup}

RDS 그룹 구성원과 EC2 서브넷의 위치만 확인한다. 같은 AZ의 조합을 RDS가 거절한다는 실험은 아니다. Multi-AZ 옵션을 켠 인스턴스, 대기 DB, 리전 간 복제는 만들지 않는다. 네트워크 접근, 장애 조치, 복구 시간은 알 수 없다.

**이해 확인:** 그룹의 AZ 수가 2면 대기 DB도 생긴 걸까요? 아직은 배치할 수 있는 위치 두 곳만 정했습니다. 이 실습에는 DB 인스턴스 자체가 없습니다.

Floci 2.6.0 구현 문서: [rds](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/rds.md), [ec2](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ec2.md)
