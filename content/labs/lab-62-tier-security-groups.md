---
title: "실습 62 · 주소가 바뀌는 앱만 DB 포트에 허용하기"
description: "DB 보안 그룹의 수신 규칙에서 포트뿐 아니라 출발지가 무엇인지 확인합니다."
weight: 62
url: /lab-62-tier-security-groups.html
---

DB 보안 그룹의 수신 규칙에서 포트뿐 아니라 출발지가 무엇인지 확인합니다.

## 설계 선택과 호출 흐름 {#flow}

**SAA-C03 1.2 · 자체 연습문제**

같은 VPC의 앱 서버 IP는 교체할 때마다 바뀝니다. 앱 계층만 PostgreSQL TCP 5432에 접근하도록 할 변경은? (하나 선택)

- A. DB 보안 그룹에 VPC 전체 CIDR을 허용한다.
- B. DB 포트에 앱의 현재 IP 한 개를 등록한다.
- C. 앱과 DB 서브넷에 같은 네트워크 ACL만 쓴다.
- D. DB 보안 그룹의 수신 규칙에서 앱 보안 그룹을 출발지로 참조한다.

**정답: D.** 그룹 참조는 고정 IP 목록을 유지하지 않고 앱 그룹에 속한 네트워크 인터페이스를 지정합니다. VPC 전체는 범위가 넓고 현재 IP는 교체 시 낡습니다. 서브넷 ACL은 앱 그룹 멤버십을 식별하지 않습니다.

**실행에서 볼 것:** 수신 규칙이 비어 있는 DB 그룹에 한 항목을 추가합니다. 재조회해서 TCP, 포트 양 끝, 출발지 그룹 ID, CIDR 부재를 모두 검사합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/62-tier-security-groups.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 62-tier-security-groups.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/62-tier-security-groups.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/62-tier-security-groups.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 21:55:07 KST] GET /_floci/health
RESULT: DB inbound rules 0 -> 1; TCP 5432 source group sg-8d8d53195f5ab3124 ; no CIDR sources
PASS: only the application group is named by the database inbound rule
CLEAN: disposable VPC absent after rule and group removal
```

## 결과 읽기와 정리 {#cleanup}

그룹 설정을 읽었을 뿐 DB 소켓 연결이나 실제 패킷 허용·차단을 시험하지 않았습니다. 실환경 경로에는 라우팅·ACL·송신 규칙도 적용됩니다.

**이해 확인:** 앱 서버를 교체할 때 DB 규칙도 바꿔야 할까요? 새 인터페이스가 같은 앱 보안 그룹을 사용한다는 조건을 확인하세요.

Floci 2.6.0 구현 문서: [ec2](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ec2.md)
