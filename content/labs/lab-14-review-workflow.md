---
title: "실습 14 · 검수가 필요한 사진만 작업 큐로 보내기"
description: "검수 불필요·필요 두 요청을 같은 Step Functions 상태 머신에 넣습니다. 두 실행이 모두 성공해도 SQS에 도착하는 작업은 다릅니다."
weight: 14
url: /lab-14-review-workflow.html
---

검수 불필요·필요 두 요청을 같은 Step Functions 상태 머신에 넣습니다. 두 실행이 모두 성공해도 SQS에 도착하는 작업은 다릅니다.

## 어떤 API를 왜 연결할까? {#flow}

사진 앱이 요청을 받을 때마다 직접 큐를 선택할 수도 있습니다. 여기서는 **결정 규칙을 상태 머신에** 적습니다. 앱은 입력을 한 번 넘기고, 나중에 어떤 길을 택했는지 실행 이력에서 확인합니다. SQS는 검수가 끝날 때까지 작업을 처리하는 서비스가 아니라, 검수자가 가져갈 요청을 보관하는 서비스입니다.

| 입력 | 상태 머신이 하는 일 | 독립적으로 확인할 곳 |
|---|---|---|
| `review: false` | `Choice`에서 `Skip`으로 가서 종료 | `GetExecutionHistory`의 방문 상태, 해당 수신 구간의 빈 큐 |
| `review: true` | `Enqueue`의 SQS 통합이 사진 ID를 `SendMessage` | 이력의 `Enqueue`와 `ReceiveMessage`로 읽은 실제 사진 ID |

스크립트는 `StartExecution`으로 시작하고 `DescribeExecution`으로 끝날 때까지 기다립니다. 메시지를 보내는 것은 Python 소비자가 아니라 상태 머신의 `arn:aws:states:::sqs:sendMessage` 작업입니다. 역할 정책의 대상도 이번 큐 하나입니다.

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/14-review-workflow.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 14-review-workflow.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/14-review-workflow.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/14-review-workflow.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 05:55:17 KST] GET /_floci/health
[2026-12-11 05:55:17 KST] start_execution {"stateMachineArn": "arn:aws:states:us-east-1:000000000000:stateMachine:photo-555ef38747d6", "input": "{\"photoId\": \"photo-555ef38747d6-Skip\", \"review\": false}"}
RESULT: review=False; states=['Decide', 'Skip']; received=0; status=SUCCEEDED
[2026-12-11 05:55:18 KST] start_execution {"stateMachineArn": "arn:aws:states:us-east-1:000000000000:stateMachine:photo-555ef38747d6", "input": "{\"photoId\": \"photo-555ef38747d6-Enqueue\", \"review\": true}"}
RESULT: review=True; states=['Decide', 'Enqueue']; received=1; status=SUCCEEDED
PASS: both executions succeeded; only the review branch delivered its photo
observed: StateMachineDoesNotExist
observed: NoSuchEntity
CLEAN: state machine, role and queue absent
```

## 결과 읽기와 정리 {#cleanup}

두 경로 모두 실행 상태는 `SUCCEEDED`였습니다. `Skip`의 수신 0건만으로 분기를 단정하지 않고 이력에 `Enqueue`가 없다는 점도 검사했습니다. `Enqueue`는 큐 전달 성공이지 **사람이 검수를 끝냈다는 뜻이 아닙니다.** 코드가 수신 메시지를 지우고 상태 머신·역할·큐를 정리합니다. 기존 Floci의 IAM 설정을 바꾸거나 실제 AWS의 역할 집행을 시험하지 않았습니다.

**이해 확인:** `DescribeExecution`의 성공만 보고 검수 요청이 만들어졌다고 말할 수 있을까요? 두 실행의 상태는 같았습니다. 실제 경로와 큐의 메시지를 함께 봐야 합니다.

Floci 2.6.0 구현 문서: [Step Functions](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/step-functions.md) · [SQS](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md) · [IAM](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/iam.md)
