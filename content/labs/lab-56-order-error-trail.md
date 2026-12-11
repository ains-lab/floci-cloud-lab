---
title: "실습 56 · 실패 큐에 들어간 주문의 원문과 사유 찾기"
description: "정상 주문과 수량이 0인 주문을 같은 경로로 보냅니다. 실패 큐에서 받은 주문 번호 하나로 오류 사유와 보관한 원문을 찾아봅니다."
weight: 56
url: /lab-56-order-error-trail.html
---

정상 주문과 수량이 0인 주문을 같은 경로로 보냅니다. 실패 큐에서 받은 주문 번호 하나로 오류 사유와 보관한 원문을 찾아봅니다.

## 설계 선택과 호출 흐름 {#flow}

**AWS 사례:** [Country Road Group의 통합 플랫폼, AWS Architecture Blog · 2026-11-19](https://aws.amazon.com/blogs/architecture/how-country-road-group-built-a-pattern-driven-integration-solution-on-aws/). 이 사례는 실패 거래를 SQS 실패 큐(DLQ)에 격리하고, 오류 정보는 DynamoDB에, 본문은 S3에 담으며 같은 상관 ID로 연결합니다. 운영자가 여러 시스템의 로그를 시간으로 짐작해 맞추지 않아도 됩니다.

1. 작업 큐에 주문을 한 건씩 넣고 읽습니다. 수량 2는 정상 처리해 큐에서 지웁니다. 수량 0은 오류 사유·원문 위치·SHA-256을 테이블에, 받은 바이트를 버킷에 기록합니다.
2. 실패 주문은 확인 처리하지 않습니다. 대기를 줄이려고 가시성 시간을 0으로 바꾸고 다시 수신을 시도합니다. DLQ로 옮기는 주체는 Python 작업자가 아니라 큐의 `RedrivePolicy`입니다.
3. 조사 경로는 **DLQ 본문 → 상관 ID → 오류 행 → S3 원문**입니다. 원본 주문과 DLQ 본문, S3에서 내려받은 바이트가 일치하는지 검사합니다. 정상 주문으로는 오류 행이 조회되지 않아야 합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/56-order-error-trail.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 56-order-error-trail.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/56-order-error-trail.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/56-order-error-trail.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 21:35:28 KST] GET /_floci/health
RESULT: order-a acknowledged, no error row; DLQ -> order-b -> nonpositive_quantity -> failed/order-b.json
PASS: archived bytes match both the submitted order and the DLQ body; SHA256 55b68c24c66e5d0ec348fcc7a8d117e54218fd96d266cad4f4642df2fc65e88a
observed: ResourceNotFoundException
observed: 404
CLEAN: both queues, table and bucket absent
```

## 결과 읽기와 정리 {#cleanup}

실습의 `maxReceiveCount=1`은 빠른 재현용입니다. 운영에서 일시적인 오류를 한 번에 격리하지 않도록 재시도 횟수를 정하세요. 오류 테이블과 S3 기록은 단일 트랜잭션이 아니므로 부분 실패·중복 기록에 대한 보완이 필요합니다. 실제 고객 원문을 공개 로그에 남기지 마세요.

**이해 확인:** DLQ에 주문이 있다는 것만으로 실패 원인을 알 수 있을까요? 이 예에서 수량 검사에 걸렸다는 근거는 같은 ID로 찾은 오류 행과 원문입니다.

Floci 2.6.0 구현 문서: [sqs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md), [dynamodb](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md), [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md)
