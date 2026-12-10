---
title: "실습 3 · 읽기 권한을 복구하고 실패한 사진 다시 처리하기"
linkTitle: "실습 3 · 권한 거부와 재처리"
description: Lambda의 읽기를 실제로 거부한 뒤, 실패 큐에서 원래 큐로 돌아온 알림으로 같은 사진을 다시 처리합니다.
weight: 3
url: /lab-03-retry.html
---

사진을 한 번 더 올려서 성공하면 **새 작업**이 성공한 것입니다. 이 실습의 목표는 사진을 다시 올리지 않고, 처음 실패했던 **그 알림**으로 처리를 끝내는 것입니다.

[![함수의 GetObject가 거부되면 소비자는 메시지를 지우지 않는다. SQS가 실패 큐로 옮긴 뒤 읽기 권한을 복구하고 원래 큐로 메시지를 되돌려 같은 사진을 처리한다.](images/lab03-flow.svg)](images/lab03-flow.svg)

그림은 실패 큐로 들어가는 길과 원래 큐로 돌아오는 길을 구분한 Archify 도식입니다. [그림 확대](images/lab03-flow.svg) · [실제 실패·복구 결과](#result)

## 따라 할 순서 {#run}

[실습 2의 전용 VM과 스크립트](lab-02-thumbnail.html#run)를 그대로 사용합니다. `lab.py`를 실행하면 `=== LAB 3 ===`부터 다음 순서로 진행합니다. 함수 ARN·역할·버킷·원본 키를 바꾸지 않습니다.

1. `photos/retry.png` 한 개에 대해서만 함수 역할에 `s3:GetObject` **명시적 거부**를 추가한 뒤 사진을 업로드합니다. 스크립트의 실습 관리자와 함수 역할은 다른 신원입니다.
2. SQS 알림을 함수에 전달합니다. `Invoke`의 HTTP 상태만 보면 실패를 놓칠 수 있습니다. 함수 오류의 `AccessDenied`가 **GetObject에서 났는지**, 결과 키 `thumbs/retry.png`가 **없는지**를 확인합니다.
3. 실패한 메시지는 삭제하지 않습니다. 대기 시간을 줄이려고 가시성 제한을 0으로 되돌리고 원래 큐를 다시 조회합니다. SQS의 `RedrivePolicy`가 수신 한도를 넘긴 메시지를 실패 큐(DLQ)로 옮깁니다. 스크립트가 실패 큐에 메시지를 직접 쓰지 않습니다.
4. 함수 역할에서 거부 문장만 제거해 읽기를 복구합니다. `StartMessageMoveTask`로 알림을 원래 큐로 돌려보낸 뒤, 처음 읽은 S3 이벤트 본문과 비교합니다. 새로 부여될 수 있는 SQS 메시지 ID를 동일성 기준으로 쓰지 않습니다.
5. 같은 함수로 다시 처리해 S3에서 썸네일의 크기와 픽셀을 확인합니다. 이때만 메시지를 삭제하고 원래 큐와 실패 큐의 대기·처리 중 메시지 수를 확인합니다.

## 실습에 사용한 스크립트 {#scripts}

실습 2와 같은 두 파일을 사용합니다. `lab.py`의 `=== LAB 3 ===`부터 읽으면 읽기 거부와 재처리가 어떻게 이어지는지 볼 수 있습니다.

{{< lab-script "photo-runtime/lab.py" "실습 2·3을 차례로 실행하고 결과를 검증하는 코드" >}}

{{< lab-script "photo-runtime/bootstrap" "Lambda가 원본 사진을 읽어 썸네일을 만드는 코드" >}}

## 실제 실행: 같은 키, 다른 권한 {#result}

실습 2에 이어 같은 VM에서 측정했습니다. 아래의 `200`은 호출 요청에 대한 응답이고, `Unhandled AccessDenied`는 함수가 S3 원본을 읽지 못했다는 뜻입니다. 곧바로 실습 관리자가 같은 키를 읽자 업로드한 바이트가 그대로 나왔습니다. `404`는 **원본이 아니라 썸네일**을 조회한 결과입니다.

```text
QUEUE EVENT photos/retry.png queue=floci-photo-9dad9c6c2a2b
[2026-12-11 04:43:26 KST] invoke(FunctionName='floci-photo-9dad9c6c2a2b', Payload=<Payload>)
LAMBDA 200 Unhandled AccessDenied
[2026-12-11 04:43:26 KST] get_object(Bucket='floci-photo-9dad9c6c2a2b', Key='photos/retry.png')
SAME KEY: function denied; lab administrator read original bytes
[2026-12-11 04:43:26 KST] head_object(Bucket='floci-photo-9dad9c6c2a2b', Key='thumbs/retry.png')
OUTPUT BEFORE REDRIVE: 404
```

## 실패 큐에서 되돌리고 재처리하기 {#redrive}

실패 큐에서 원래 알림을 확인한 뒤 역할 정책에서 해당 키의 거부만 제거했습니다. `start_message_move_task`의 출발지는 실패 큐(`-dlq`), 목적지는 원래 큐입니다. 사진은 다시 올리지 않았습니다.

```text
[2026-12-11 04:43:28 KST] receive_message(QueueUrl='http://127.0.0.1:4566/000000000000/floci-photo-9dad9c6c2a2b-dlq', MaxNumberOfMessages=1, WaitTimeSeconds=1, VisibilityTimeout=30)
QUEUE EVENT photos/retry.png queue=floci-photo-9dad9c6c2a2b-dlq
```

```text
[2026-12-11 04:43:28 KST] start_message_move_task(SourceArn='arn:aws:sqs:us-east-1:000000000000:floci-photo-9dad9c6c2a2b-dlq', DestinationArn='arn:aws:sqs:us-east-1:000000000000:floci-photo-9dad9c6c2a2b')
[2026-12-11 04:43:28 KST] receive_message(QueueUrl='http://127.0.0.1:4566/000000000000/floci-photo-9dad9c6c2a2b', MaxNumberOfMessages=1, WaitTimeSeconds=1, VisibilityTimeout=30)
QUEUE EVENT photos/retry.png queue=floci-photo-9dad9c6c2a2b
[2026-12-11 04:43:28 KST] invoke(FunctionName='floci-photo-9dad9c6c2a2b', Payload=<Payload>)
LAMBDA 200 OK thumbs/retry.png
[2026-12-11 04:43:28 KST] get_object(Bucket='floci-photo-9dad9c6c2a2b', Key='thumbs/retry.png')
PNG photos/retry.png 128x80 -> thumbs/retry.png 32x20; pixels match
```

```text
REDRIVE: same S3 event; source and DLQ empty
```

스크립트는 최초 수신·실패 큐 수신·재처리 수신 때의 **이벤트 JSON 전체**를 대조합니다. 성공 메시지를 삭제한 뒤 두 큐에서 대기 중·처리 중 메시지 수를 각각 조회했고 모두 0이었습니다. [권한 설정부터 삭제까지 전체 실행 기록](labs/photo-runtime/run.txt)

## 정리와 한계

실습 2·3이 만든 두 원본과 결과물, 버킷, 두 큐, 함수, 인라인 정책과 역할만 삭제합니다. 전용 VM을 종료하면 실행기와 임시 로컬 로그도 함께 정리할 수 있습니다. 공유 `aws-lab`을 재시작하거나 실제 AWS IAM을 바꾸는 절차가 아닙니다.

```text
[2026-12-11 04:43:29 KST] delete_bucket(Bucket='floci-photo-9dad9c6c2a2b')
[2026-12-11 04:43:29 KST] get_role(RoleName='floci-photo-9dad9c6c2a2b')
[2026-12-11 04:43:29 KST] get_function(FunctionName='floci-photo-9dad9c6c2a2b')
CLEAN: bucket, both queues, function and role absent
GUEST_LAB_EXIT=0
```

버킷·두 큐·함수·역할이 남지 않았음을 확인한 뒤 일회용 VM을 종료했습니다. 실제 AWS의 재시도 시간이나 처리 보장을 검증한 것은 아닙니다.
