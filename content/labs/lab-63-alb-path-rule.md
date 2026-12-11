---
title: "실습 63 · 같은 주소에서 교정본 요청만 다른 서버로 보내기"
description: "교정본을 처리하는 서버만 따로 늘리려 합니다. ALB 리스너에서 교정본 경로와 나머지 경로에 어떤 대상 그룹이 지정됐는지 읽습니다."
weight: 63
url: /lab-63-alb-path-rule.html
---

교정본을 처리하는 서버만 따로 늘리려 합니다. ALB 리스너에서 교정본 경로와 나머지 경로에 어떤 대상 그룹이 지정됐는지 읽습니다.

## 설계 선택과 호출 흐름 {#flow}

**SAA-C03 영역 2 · 복원력 있는 아키텍처 설계 / 과제 2.1 · 확장 가능하고 느슨하게 결합된 아키텍처 설계**

**자체 연습문제 (4개 중 1개 선택).** 인쇄소의 주문 웹과 교정본 뷰어는 같은 호스트와 포트를 쓴다. 주문 웹은 그대로 두고 `/proof/*` 요청을 처리하는 서버만 별도로 늘리려 한다. 고객 주소와 앱 코드를 바꾸지 않고 두 서버 집합을 어떻게 구분할까?

- A. Route 53 가중치 레코드로 같은 호스트의 요청을 두 서버 집합에 나눈다.
- B. ALB 리스너의 `/proof/*` 규칙은 교정본 대상 그룹으로, 기본 동작은 주문 웹 대상 그룹으로 전달한다.
- C. ALB 기본 동작에서 두 대상 그룹에 가중치를 주고 교정본 그룹의 비율을 낮춘다.
- D. NLB의 TCP 리스너가 같은 포트에서 URL 경로를 검사하도록 구성한다.

**정답: B.** `/proof/42`와 `/orders/42`는 호스트와 포트가 같아도 HTTP 경로가 다르다. ALB는 조건에 맞는 규칙이 없을 때 기본 동작을 적용한다. A의 DNS 조회에는 경로가 들어가지 않는다. C는 요청의 비율을 나눌 뿐 어떤 경로가 교정본인지 구분하지 않는다. D의 TCP 리스너는 HTTP 경로를 판정하지 않는다.

**실습 절차와 판정:** 두 AZ의 기본 서브넷을 조회해 내부 ALB를 구성하고, 대상은 등록하지 않는다. 첫 `DescribeRules` 응답에서 기본 규칙 하나가 주문 웹 그룹을 가리키는지 본다. 규칙을 추가한 뒤 같은 리스너를 다시 읽는다. 우선순위 `10`의 조건이 `path-pattern=/proof/*`이고 그 `forward` 대상은 교정본 그룹이어야 한다. `default`의 규칙 ARN과 주문 웹 대상은 처음과 같아야 한다. 사용자 규칙을 지운 뒤에는 처음 규칙 하나만 남는지도 확인한다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-listeners.html#listener-rules)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/63-alb-path-rule.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 63-alb-path-rule.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/63-alb-path-rule.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/63-alb-path-rule.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 22:01:40 KST] GET /_floci/health
RESULT: priority 10 /proof/* -> arn:aws:elasticloadbalancing:us-east-1:000000000000:targetgroup/photo-e24063ff82ba-proof/ca5460ef6dbb4059 ; default -> arn:aws:elasticloadbalancing:us-east-1:000000000000:targetgroup/photo-e24063ff82ba-web/84b49fc5761244db
PASS: the new path rule and the unchanged default name different target groups
CLEAN: custom rule absent before listener removal; ALB and both target groups absent
```

## 결과 읽기와 정리 {#cleanup}

검사 대상은 리스너에 저장된 조건과 동작이다. Floci는 리스너 소켓을 열 수 있으나 실습은 그 포트로 요청을 보내지 않는다. 정상 응답, 대상 상태, 실제 트래픽 분배나 AZ 장애 복구를 검증하지 않는다.

**이해 확인:** `/orders/42?next=/proof/7`도 교정본 그룹에 해당할까요? 경로는 `/orders/42`입니다. 이 규칙은 쿼리 문자열을 보지 않으므로 설계상 기본 대상입니다.

Floci 2.6.0 구현 문서: [elb](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/elb.md), [ec2](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ec2.md)
