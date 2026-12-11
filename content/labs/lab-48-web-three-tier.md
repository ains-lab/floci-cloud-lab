---
title: "실습 48 · 웹 3계층: 화면의 주문이 데이터베이스에 남기까지"
description: "사진 인화 주문을 받는 웹 계층, 수량을 판정하는 애플리케이션 계층, 주문을 보관하는 데이터 계층을 나눕니다. 화면의 성공 문구와 실제 저장 행을 따로 확인합니다."
weight: 48
url: /lab-48-web-three-tier.html
---

사진 인화 주문을 받는 웹 계층, 수량을 판정하는 애플리케이션 계층, 주문을 보관하는 데이터 계층을 나눕니다. 화면의 성공 문구와 실제 저장 행을 따로 확인합니다.

## 설계 선택과 호출 흐름 {#flow}

**요청 흐름:** 고객 → 웹 서버(폼·HTML) → 주문 API(JSON·수량 규칙) → DynamoDB(주문 행). 응답은 반대 순서로 돌아옵니다.

1. 웹 서버와 주문 API를 서로 다른 루프백 포트에서 엽니다. 웹 서버는 DB 클라이언트를 쓰지 않고 API에만 요청합니다.
2. 같은 주문 번호에 수량 0과 2를 차례로 제출합니다. API가 0을 거절하면 웹 응답은 422이고, 운영자가 테이블을 읽어도 행이 없어야 합니다.
3. 수량 2의 승인 응답에서 HTML 영수증을 읽고, 별도의 DB 조회에서 주문 번호와 저장 수량을 대조합니다. 운영 배치에서는 웹/로드밸런서, 앱 서버, 비공개 DB를 따로 확장할 수 있습니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/whitepapers/latest/serverless-multi-tier-architectures-api-gateway-lambda/three-tier-architecture-overview.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/48-web-three-tier.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 48-web-three-tier.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/48-web-three-tier.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/48-web-three-tier.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 12:47:04 KST] GET /_floci/health
RESULT: qty=0 -> HTTP 422, no row; qty=2 -> HTTP 201, stored qty=2
PASS: HTML receipt and independent database read match for photo-3aab09e33221
observed: ResourceNotFoundException
CLEAN: both HTTP listeners closed and order table absent
```

## 결과 읽기와 정리 {#cleanup}

두 HTTP 서버는 한 Python 프로세스의 별도 스레드이고 데이터 계층은 Floci입니다. 실제 ALB·EC2·RDS, 서브넷 분리, 인증이나 고가용성을 배포한 실습이 아닙니다. 이 예제는 공개 서비스용 서버가 아닙니다.

**이해 확인:** DB에 직접 쓰면 더 간단하지 않을까요? 모든 클라이언트가 수량 규칙을 똑같이 지켜야 하므로, 이 설계에서는 판단을 주문 API 한 곳에 둡니다.

Floci 2.6.0 구현 문서: [dynamodb](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md)
