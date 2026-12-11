---
title: "실습 59 · NAT 없이 S3에 접근할 두 서브넷의 경로"
description: "S3 게이트웨이 엔드포인트 하나에 두 라우팅 테이블이 모두 연결돼 있는지 확인합니다."
weight: 59
url: /lab-59-s3-gateway-route.html
---

S3 게이트웨이 엔드포인트 하나에 두 라우팅 테이블이 모두 연결돼 있는지 확인합니다.

## 설계 선택과 호출 흐름 {#flow}

**SAA-C03 4.4 · 자체 연습문제**

두 프라이빗 서브넷이 서로 다른 라우팅 테이블을 씁니다. 같은 리전 S3에 인터넷을 거치지 않고 연결하며 엔드포인트의 시간당 비용도 피하려면? (하나 선택)

- A. 각 AZ에 NAT 게이트웨이를 만든다.
- B. S3 게이트웨이 엔드포인트에 두 테이블을 연결한다.
- C. S3 인터페이스 엔드포인트를 각 AZ에 배치한다.
- D. 버킷 정책만 바꾼다.

**정답: B.** 게이트웨이 엔드포인트는 별도 엔드포인트 요금 없이 같은 리전 S3 경로를 제공합니다. NAT와 인터페이스 엔드포인트에는 요금이 있고, 버킷 정책은 경로를 만들지 않습니다.

**실행에서 볼 것:** 두 테이블 중 하나만 연결하고 조회한 뒤, 같은 엔드포인트에 나머지 테이블을 연결해 ID 집합을 비교합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/59-s3-gateway-route.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 59-s3-gateway-route.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/59-s3-gateway-route.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/59-s3-gateway-route.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 21:51:44 KST] GET /_floci/health
RESULT: associated route tables before: ['rtb-bb0cd52e'] after: ['rtb-4165b930', 'rtb-bb0cd52e']
PASS: the second table was absent until explicitly associated with the same S3 gateway endpoint
CLEAN: disposable VPC absent after endpoint and route table deletion
```

## 결과 읽기와 정리 {#cleanup}

엔드포인트와 라우팅 테이블의 연결 설정만 검증합니다. 서브넷·EC2를 만들거나 패킷을 보내지 않았고 버킷 권한·비용도 측정하지 않았습니다.

**이해 확인:** 한 서브넷에서만 S3 접근이 실패한다면? 두 서브넷에서 실제로 사용하는 테이블부터 확인하세요.

Floci 2.6.0 구현 문서: [ec2](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ec2.md)
