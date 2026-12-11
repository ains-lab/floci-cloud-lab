---
title: "실습 40 · 인프라 변경안을 실제 큐 생성과 구별하기"
description: "기존 큐를 둔 채 두 번째 큐를 추가하는 변경안을 만듭니다. 변경 세트의 예고, 실행 전 실제 목록, 실행 후 실제 목록을 한 번씩 대조합니다."
weight: 40
url: /lab-40-changeset-preview.html
---

기존 큐를 둔 채 두 번째 큐를 추가하는 변경안을 만듭니다. 변경 세트의 예고, 실행 전 실제 목록, 실행 후 실제 목록을 한 번씩 대조합니다.

## 설계 선택과 호출 흐름 {#flow}

1. `CreateStack`으로 원본 큐를 만든 뒤 합성 메시지를 한 건 보내고, SQS가 반환한 `MessageId`를 기록합니다.
2. 큐를 하나 추가한 템플릿으로 `CreateChangeSet(UPDATE)` 후 `DescribeChangeSet`을 조회합니다. 예고된 논리 자원은 `Extra`이며 이때 SQS에는 아직 없어야 합니다.
3. `ExecuteChangeSet` 후 스택 완료를 기다립니다. `GetQueueUrl`로 두 큐의 주소를 확인합니다. 원본 큐에서 변경 전에 보낸 메시지를 꺼내 ID와 본문까지 대조합니다. 같은 주소가 조회된 것만으로는 대기 중이던 메시지가 남았는지 알 수 없습니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-changesets.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/40-changeset-preview.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 40-changeset-preview.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/40-changeset-preview.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/40-changeset-preview.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 12:10:11 KST] GET /_floci/health
observed: AWS.SimpleQueueService.NonExistentQueue
RESULT: preview reported Add Extra; extra queue not yet present
RESULT: before update sent 97c0f4e8-25fb-4b7e-8d29-50be0bdeb821; after update received 97c0f4e8-25fb-4b7e-8d29-50be0bdeb821
PASS: same MessageId and body in the original queue after the update; extra queue now reachable
observed: AWS.SimpleQueueService.NonExistentQueue
observed: AWS.SimpleQueueService.NonExistentQueue
CLEAN: stack deletion completed and both queues absent
```

## 결과 읽기와 정리 {#cleanup}

소규모 큐 추가만 시험합니다. 변경안을 만들 수 있다는 것이 모든 리소스의 업데이트·롤백 성공을 예측하는 것은 아닙니다. 실제 AWS의 승인 권한·교체 시 중단 시간은 별도 검토 대상입니다.

**이해 확인:** 추가 예정 큐가 변경 세트에 보이면 소비자를 시작해도 될까요? 아직은 안 됩니다. 실행과 실재 여부를 각각 확인하세요.

Floci 2.6.0 구현 문서: [cloudformation](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cloudformation.md), [sqs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md)
