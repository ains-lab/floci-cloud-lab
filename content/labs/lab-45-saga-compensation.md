---
title: "실습 45 · 인쇄 주문이 거절되면 예약한 수량 돌려놓기"
description: "사진 인화용 재고를 먼저 예약합니다. 후속 검수가 거절되면 앞선 쓰기를 지우는 대신 반대 업무인 예약 해제를 수행합니다."
weight: 45
url: /lab-45-saga-compensation.html
---

사진 인화용 재고를 먼저 예약합니다. 후속 검수가 거절되면 앞선 쓰기를 지우는 대신 반대 업무인 예약 해제를 수행합니다.

## 설계 선택과 호출 흐름 {#flow}

1. 인화 주문 두 건을 같은 재고에서 예약합니다. 주문별 상태 변경과 재고 차감은 `TransactWriteItems`로 묶어 예약 단계를 마칩니다.
2. 조정자가 한 건은 승인해 출고 상태로 남기고, 나머지는 합성 검수 결과에 따라 거절합니다. 거절 건에만 재고를 돌려주고 주문 상태를 `compensated`로 바꿉니다.
3. 거절 건의 해제를 한 번 더 요청합니다. 상태 조건이 거부해야 재고가 이중 복원되지 않습니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/saga-orchestration.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/45-saga-compensation.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 45-saga-compensation.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/45-saga-compensation.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/45-saga-compensation.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 12:02:40 KST] GET /_floci/health
observed: TransactionCanceledException
RESULT: stock 3 -> 1 after reservations -> 2 after one release; duplicate release rejected
PASS: shipped order retained its unit; only rejected reservation restored
observed: ResourceNotFoundException
CLEAN: inventory and orders table absent
```

## 결과 읽기와 정리 {#cleanup}

단계 사이에는 독립된 커밋이 있습니다. 보상은 첫 거래를 시간상 되감는 것이 아니라 새 업무 거래입니다. 실제 결제·인쇄 서비스나 조정자 장애 후 재개는 재현하지 않았습니다.

**이해 확인:** 재고는 최초 수량으로 돌아가야 할까요? 아닙니다. 승인된 주문은 예약분을 사용했으므로 거절된 한 건의 수량만 되돌려야 합니다.

Floci 2.6.0 구현 문서: [dynamodb](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md)
