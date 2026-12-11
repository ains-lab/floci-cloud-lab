---
title: "실습 23 · 사진 상태와 발행할 이벤트를 한 번에 기록하기"
description: "사진 승인은 끝났는데 구독자는 아무 알림도 받지 못했다면 어디서 복구할까요? DynamoDB의 발행 대기 기록과 SQS 수신 결과를 대조합니다."
weight: 23
url: /lab-23-transactional-outbox.html
---

사진 승인은 끝났는데 구독자는 아무 알림도 받지 못했다면 어디서 복구할까요? DynamoDB의 발행 대기 기록과 SQS 수신 결과를 대조합니다.

## 설계 선택과 호출 흐름 {#flow}

1. 승인 서비스는 `TransactWriteItems` 한 번에 상태와 발행 대기 행을 씁니다. 먼저 이미 존재하는 사진으로 충돌을 만들어 대기 행도 남지 않는지 봅니다.
2. 새 사진으로 성공시킨 다음 중계 작업자를 아직 실행하지 않습니다. DB에 두 행이 있어도 큐가 빈 것을 확인합니다.
3. 중계자만 대기 행을 읽어 `SendMessage`를 호출하고 발행 완료로 표시합니다. 소비자가 받은 업무 ID를 사진 ID와 대조합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/23-transactional-outbox.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 23-transactional-outbox.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/23-transactional-outbox.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/23-transactional-outbox.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 11:31:51 KST] GET /_floci/health
observed: TransactionCanceledException
RESULT: rejected transaction left no event; approved photo has pending event but no queue message
PASS: relay delivered matching photo ID from committed outbox row
observed: ResourceNotFoundException
CLEAN: table and queue absent
```

## 결과 읽기와 정리 {#cleanup}

이 실습은 중계 호출을 뒤로 미뤘을 때 남는 복구 단서를 검증합니다. 발송과 완료 표시는 한 트랜잭션이 아닙니다. 둘 사이에서 중단되면 같은 이벤트가 재발행될 수 있어 소비자 멱등 처리가 필요합니다.

**이해 확인:** DB 트랜잭션 성공이 곧 SQS 전달 완료일까요? 아닙니다. 중계 전에는 발행할 **의도**만 영속화됩니다.

Floci 2.6.0 구현 문서: [dynamodb](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md), [sqs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md)
