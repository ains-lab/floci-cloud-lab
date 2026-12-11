---
title: "실습 67 · 들쑥날쑥한 주문량에 맞춰 DynamoDB 처리 모드 바꾸기"
description: "고정 읽기·쓰기 용량을 설정한 테이블을 요청 단위 모드로 전환한 뒤 기존 주문을 다시 읽습니다."
weight: 67
url: /lab-67-ddb-capacity-mode.html
---

고정 읽기·쓰기 용량을 설정한 테이블을 요청 단위 모드로 전환한 뒤 기존 주문을 다시 읽습니다.

## 설계 선택과 호출 흐름 {#flow}

**SAA-C03 4.3 · 자체 연습문제**

초기 서비스의 요청량은 예측하기 어렵고 용량 조정 담당자도 없습니다. 고정 용량을 미리 정하지 않고 혼잡 시간에 대비하려면? (하나 선택)

- A. 고정 처리량을 과거 평균에 맞춘다.
- B. 테이블을 온디맨드 모드로 전환한다.
- C. 테이블에 TTL을 붙인다.
- D. 모든 항목에 강력한 일관성 읽기를 사용한다.

**정답: B.** 온디맨드는 용량 수치를 미리 정하지 않고 요청 단위로 처리합니다. 평균 기준의 고정 용량은 급증 조건에 맞지 않고 TTL·읽기 일관성은 용량 관리 방식이 아닙니다.

**실행에서 볼 것:** 기존 용량과 저장한 항목을 확인하고 모드를 바꾼 뒤 같은 키를 강한 일관성으로 읽습니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadWriteCapacityMode.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/67-ddb-capacity-mode.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 67-ddb-capacity-mode.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/67-ddb-capacity-mode.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/67-ddb-capacity-mode.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 22:05:27 KST] GET /_floci/health
RESULT: initial RCU/WCU=5/5; updated mode= PAY_PER_REQUEST ; original item still readable
PASS: changed capacity management without replacing the item
observed: ResourceNotFoundException
CLEAN: table absent
```

## 결과 읽기와 정리 {#cleanup}

부하를 발생시키거나 비용·스로틀링을 측정하지 않았습니다. 온디맨드도 무제한은 아니며, 예측 가능한 꾸준한 트래픽에서는 프로비저닝 방식과 실제 비용을 비교해야 합니다.

**이해 확인:** 언제 프로비저닝을 다시 후보로 넣을까요? 트래픽 예측과 여유 용량 비용을 숫자로 비교할 수 있을 때입니다.

Floci 2.6.0 구현 문서: [dynamodb](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md)
