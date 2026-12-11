---
title: "실습 64 · 두 AZ에 배포를 준비하되 인스턴스는 아직 띄우지 않기"
description: "행사 시작 전에는 서버가 필요 없습니다. Auto Scaling 그룹의 최대 크기만 바꿔서 배치 후보와 현재 요청한 대수를 구별합니다."
weight: 64
url: /lab-64-asg-zero-capacity.html
---

행사 시작 전에는 서버가 필요 없습니다. Auto Scaling 그룹의 최대 크기만 바꿔서 배치 후보와 현재 요청한 대수를 구별합니다.

## 설계 선택과 호출 흐름 {#flow}

**SAA-C03 영역 2 · 복원력 있는 아키텍처 설계 / 과제 2.2 · 고가용성 또는 내결함성 아키텍처 설계**

**자체 연습문제 (4개 중 1개 선택).** 공연 예매팀이 개장 전 배포 구성을 검토한다. 개장 뒤에는 한 VPC 안의 두 AZ에 같은 이미지와 인스턴스 유형으로 서버를 배치할 수 있어야 한다. 지금은 한 대도 요청하지 않고, 개장 승인 뒤 늘릴 수 있는 상한만 네 대로 정하려 한다. 어느 구성이 맞을까?

- A. 한 AZ의 서브넷 두 개와 시작 템플릿 버전 1을 지정한다. 최소/원하는/최대 용량은 0/0/4로 둔다.
- B. 서로 다른 AZ의 서브넷과 버전 1을 지정한다. 세 용량을 0/4/4로 둔다.
- C. 서로 다른 AZ의 서브넷과 버전 1을 지정한다. 세 용량을 2/2/4로 둔다.
- D. 서로 다른 AZ의 서브넷과 버전 1을 지정한다. 세 용량을 0/0/4로 둔다.

**정답: D.** 그룹의 서브넷은 어디에 배치할 수 있는지, 시작 템플릿 버전은 무엇을 시작할지 정한다. 원하는 용량은 지금 유지할 대수이고 최대 용량은 상한이다. A는 서브넷이 둘이어도 AZ가 하나다. B는 즉시 네 대를 요청한다. C는 개장 전에도 두 대를 유지하도록 한다.

**실습 절차와 판정:** 기본 VPC에서 AZ가 다른 서브넷 두 개를 읽고, 새 시작 템플릿의 버전 `1`을 참조하는 그룹을 0/0/0으로 만든다. 첫 `DescribeAutoScalingGroups` 응답을 읽은 뒤 `MaxSize`만 4로 올려 다시 읽는다. 최소/원하는/최대 값이 0/0/0에서 0/0/4로 바뀌되, 두 응답 모두 `Instances`는 비어 있고 서브넷 ID 두 개, AZ 두 개, 템플릿 ID와 버전은 그대로여야 한다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/autoscaling/ec2/userguide/asg-capacity-limits.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/64-asg-zero-capacity.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 64-asg-zero-capacity.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/64-asg-zero-capacity.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/64-asg-zero-capacity.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 22:02:59 KST] GET /_floci/health
RESULT: min/desired/max = (0, 0, 0) ; members = 0 ; AZs = ['us-east-1a', 'us-east-1b']
RESULT: min/desired/max = (0, 0, 4) ; members = 0 ; AZs = ['us-east-1a', 'us-east-1b']
PASS: raising only the ceiling preserved zero desired capacity, two zones and template version 1
CLEAN: group and launch template absent; default subnets left in place
```

## 결과 읽기와 정리 {#cleanup}

원하는 용량은 처음부터 끝까지 0이며 조정 정책이나 예약 작업도 만들지 않는다. 두 AZ를 지정했다는 사실만으로 가용 용량이나 서비스 연속성이 생기지는 않는다. 인스턴스 기동, AZ 간 실제 분산, 장애 감지와 대체 시간은 시험하지 않는다.

**이해 확인:** 최대 크기를 4로 올렸는데도 구성원이 0이면 실패일까요? 원하는 용량이 0이면 구성원이 없는 것이 의도한 상태입니다. 실제로 두 AZ에서 서비스를 제공하는지는 별개의 검증입니다.

Floci 2.6.0 구현 문서: [autoscaling](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/autoscaling.md), [ec2](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ec2.md)
