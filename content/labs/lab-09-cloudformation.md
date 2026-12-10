---
title: "실습 9 · 스택을 지우면 SQS 큐도 사라질까?"
linkTitle: "실습 9 · 스택을 지우면 SQS 큐도 사라질까?"
description: CloudFormation이 만든 큐를 SQS에서 직접 조회하고, 스택을 삭제한 다음 같은 큐가 없어졌는지 확인합니다.
weight: 9
url: /lab-09-cloudformation.html
---

CloudFormation이 만든 큐를 SQS에서 직접 조회하고, 스택을 삭제한 다음 같은 큐가 없어졌는지 확인합니다.

## 무엇을 비교하나? {#flow}

1. 큐 하나를 선언한 템플릿을 준비합니다. 스택 생성 전에 같은 이름의 큐가 없는지 확인합니다.
2. 스택이 `CREATE_COMPLETE`가 되면 선언한 큐의 URL을 SQS에서 구합니다. 큐 속성도 읽어 템플릿에 넣은 가시성 제한과 비교합니다.
3. 큐를 직접 삭제하지 않고 **스택만** 삭제합니다. 스택과 큐를 각각 다시 조회해 정리를 확인합니다.

## 직접 따라 하기 {#run}

터미널 A에서 [기존 Floci 연결 방법]({{< relref "install.md#connect" >}})대로 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 스크립트는 `127.0.0.1:4566`의 Floci 2.6.0인지 확인한 뒤 실행하며 실제 AWS 키는 필요 없습니다. [공통 연결 파일](labs/series/floci_lab.py)과 [이번 실습 코드](labs/series/09-cloudformation.py)를 같은 폴더에 각각 `floci_lab.py`와 `09-cloudformation.py`로 저장합니다. Python 3의 가상환경에서 다음과 같이 실행하세요. 격리 환경이라면 SDK를 먼저 준비합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 09-cloudformation.py
```

## 실습에 사용한 스크립트 {#scripts}

첫 번째 파일은 직접 실행하는 코드이고, `floci_lab.py`는 옆에 두고 불러오는 공통 파일입니다. 파일명을 펼치면 전체 코드를 볼 수 있습니다.

{{< lab-script "series/09-cloudformation.py" "이번 실습의 실행·검증 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 연결과 호출 시각 기록에 쓰는 공통 코드" >}}

## 실제 호출과 결과 {#result}

다음은 같은 실행에서 기록한 한국 시각(KST), SDK 메서드·인자, 확인한 값입니다. 매번 새 실습 이름을 쓰므로 그대로 입력할 필요는 없습니다. [전체 실행 기록](labs/series/09-cloudformation.txt)

```text
[2026-12-11 05:26:36 KST] GET /_floci/health
Floci 2.6.0 UP; lab = photo-0d83898bf115
[2026-12-11 05:26:36 KST] list_queues {"QueueNamePrefix": "photo-0d83898bf115"}
[2026-12-11 05:26:36 KST] create_stack {"StackName": "photo-0d83898bf115", "TemplateBody": "{\"AWSTemplateFormatVersion\": \"2010-09-09\", \"Resources\": {\"PhotoQueue\": {\"Type\": \"AWS::SQS::Queue\", \"Properties\": {\"QueueName\": \"photo-0d83898bf115\", \"VisibilityTimeout\": 27}}}}"}
[2026-12-11 05:26:36 KST] describe_stacks {"StackName": "arn:aws:cloudformation:us-east-1:000000000000:stack/photo-0d83898bf115/f6488900-f56e-4730-b782-688c15838558"}
[2026-12-11 05:26:36 KST] get_queue_url {"QueueName": "photo-0d83898bf115"}
[2026-12-11 05:26:36 KST] get_queue_attributes {"QueueUrl": "http://127.0.0.1:4566/000000000000/photo-0d83898bf115", "AttributeNames": ["VisibilityTimeout"]}
observed: CREATE_COMPLETE photo-0d83898bf115 27
PASS: stack-created queue exists in SQS; visibility timeout=27
[2026-12-11 05:26:36 KST] delete_stack {"StackName": "arn:aws:cloudformation:us-east-1:000000000000:stack/photo-0d83898bf115/f6488900-f56e-4730-b782-688c15838558"}
[2026-12-11 05:26:36 KST] get_queue_url {"QueueName": "photo-0d83898bf115"}
observed: AWS.SimpleQueueService.NonExistentQueue
[2026-12-11 05:26:36 KST] list_queues {"QueueNamePrefix": "photo-0d83898bf115"}
CLEAN: stack deleted; SQS queue absent without DeleteQueue
```

## 정리와 해석 {#cleanup}

검증 대상은 `AWS::SQS::Queue` 한 종류입니다. 다른 자원 유형도 같은 수준으로 작동한다고 확대해석하지 않습니다. `PASS`는 위 비교를 통과한 시점, `CLEAN`은 정리 확인 또는 읽기 전용 실습 종료 시점입니다.

Floci 2.6.0 구현 문서: [cloudformation](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cloudformation.md) · [sqs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md)
