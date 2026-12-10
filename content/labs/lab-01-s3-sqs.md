---
title: "실습 1 · S3에 올린 이미지의 알림을 SQS에서 받기"
linkTitle: "실습 1 · S3 → SQS"
description: 작은 이미지 한 장으로 파일 저장과 이벤트 전달을 따로 검증합니다. 따라 할 스크립트와 실행 직전 한국 시각, 실제 출력이 있습니다.
weight: 1
url: /lab-01-s3-sqs.html
---

**S3에는 이미지가 남고, SQS에는 그 이미지가 어디에 있는지 알려 주는 메시지가 도착합니다.** 이번 실습에서는 산과 해를 그린 작은 SVG 파일을 올렸습니다. 내려받은 파일은 원본과 같았고, 큐에서 받은 `ObjectCreated:Put` 알림에는 방금 올린 버킷 이름과 객체 키가 그대로 들어 있었습니다. 메시지를 손으로 보내거나 Lambda를 실행하지 않았습니다.

## S3에서 SQS까지: 파일과 알림의 경로 {#flow}

[![로컬 AWS CLI로 S3에 이미지를 올리면 Floci가 SQS에 객체 생성 알림을 보낸다. CLI는 S3에서 파일을 내려받고 SQS에서 알림을 읽어 버킷 이름과 객체 키를 대조한다.](images/lab01-flow.svg)](images/lab01-flow.svg)

[Archify](https://github.com/tt-a1i/archify/tree/528adc47b50aae0bc4bf04fe1e6c1c3c465b6e45)로 그린 실습 흐름입니다. 위에서 아래로 읽으세요. S3에서 SQS로 향하는 화살표는 **파일 전송이 아니라 객체 생성 알림**입니다. 파일은 `GetObject`로 S3에서 받고, 알림은 `ReceiveMessage`로 SQS에서 읽습니다.

**실제 실행 화면**

[![S3 업로드 명령과 SQS에서 읽은 알림의 실제 출력. 위쪽 명령의 버킷과 키가 아래쪽 이벤트의 bucket과 key에 일치한다.](images/lab01-event.png)](images/lab01-event.png)

**그림 읽는 법:** 위쪽 `--bucket`과 `--key`를 아래쪽 `bucket=`과 `key=`에 각각 대조해 보세요. 이 그림은 이번 CLI 실행 로그의 두 부분을 한 화면에 놓고 캡처한 것입니다. AWS 콘솔 화면이 아닙니다.

## 직접 따라 하기 {#run}

1. **터미널 A:** [설치 절차서의 접속 단계]({{< relref "install.md#connect" >}})에 따라 `aws-lab`의 `svc/floci`로 포트 포워딩을 엽니다. `Forwarding from 127.0.0.1:4566`이 나오면 이 창을 열어 두세요. 이미 설치된 Floci를 다시 설치할 필요는 없습니다.
2. **같은 컴퓨터의 터미널 B:** Bash, AWS CLI(`aws`), `jq`, Python 3, `curl`, `cmp`, `sha256sum`이 필요합니다. [이번에 실행한 스크립트](labs/01-s3-sqs.sh)를 `01-s3-sqs.sh`로 저장하고 내용을 확인한 뒤 실행하세요.

```bash
bash 01-s3-sqs.sh
```

3. `PASS: bucket + key match`와 `remaining bucket=0 queue=0`까지 확인하면 끝입니다. **터미널 A에서 `Ctrl+C`**를 눌러 통로만 닫으세요. Floci 배포는 그대로 둡니다.

스크립트는 로컬 주소 `http://127.0.0.1:4566`, 리전 `us-east-1`, 실습용 가짜 키만 사용합니다. 실행할 때마다 새 이름을 만들고 그 이름의 버킷·큐가 이미 있으면 중단합니다. 아래의 이름과 시각은 복사할 입력이 아니라 **이번 실행 기록**입니다. `$` 앞의 시각은 명령을 시작하기 직전에 찍었습니다.

## 실습에 사용한 스크립트 {#scripts}

파일명을 펼치면 실습에 사용한 Bash 스크립트 전체를 볼 수 있습니다.

{{< lab-script "01-s3-sqs.sh" "이미지 업로드, 알림 수신과 정리" >}}

## 1. 큐를 먼저 만들고 알림 연결하기

버킷은 파일을 담는 곳이고, 큐는 알림을 기다리는 곳입니다. 스크립트는 표준 큐를 만든 뒤 `get-queue-attributes`로 그 큐의 ARN(자원 식별자)을 구합니다. **파일을 올리기 전에** 이 ARN과 `s3:ObjectCreated:Put`을 버킷에 등록합니다. 순서를 바꾸면 이미 끝난 업로드는 이번 규칙의 대상이 아닙니다.

**실제 출력:** 알림 설정 명령은 출력 없이 끝났습니다. 곧이어 설정을 다시 읽어 대상 큐와 이벤트 종류를 확인했습니다. 아래 JSON은 응답에서 해당 큐 설정만 골라낸 것입니다.

```text
[2026-12-11 03:42:27 KST]
$ labaws s3api put-bucket-notification-configuration --bucket floci-photo-034801512ba74f08 --notification-configuration file://notification.json
[2026-12-11 03:42:27 KST]
$ labaws s3api get-bucket-notification-configuration --bucket floci-photo-034801512ba74f08
{
  "Id": "photo-put",
  "QueueArn": "arn:aws:sqs:us-east-1:000000000000:floci-events-034801512ba74f08",
  "Events": [
    "s3:ObjectCreated:Put"
  ]
}
```

## 2. S3에 파일이 저장됐는지 확인하기 {#data}

`put-object`로 SVG를 올리고 `get-object`로 다른 파일에 받습니다. 다운로드 결과 `204`는 HTTP 상태 코드가 아니라 **파일 크기(바이트)**입니다. `cmp`가 차이를 찾지 못해 아무것도 출력하지 않았고, 두 파일의 SHA-256도 같습니다. 여기까지는 **저장 성공**이지, 아직 알림 성공은 아닙니다.

```text
[2026-12-11 03:42:27 KST]
$ labaws s3api put-object --bucket floci-photo-034801512ba74f08 --key photos/034801512ba74f08.svg --body photo.svg --content-type image/svg+xml
{
    "ETag": "\"6d86c2b0e2c3e37dca633d5283473d40\"",
    "ChecksumCRC32": "0Uk16Q==",
    "ChecksumType": "FULL_OBJECT",
    "ServerSideEncryption": "AES256"
}
[2026-12-11 03:42:28 KST]
$ labaws s3api get-object --bucket floci-photo-034801512ba74f08 --key photos/034801512ba74f08.svg copy.svg --query ContentLength --output text
204
[2026-12-11 03:42:28 KST]
$ cmp photo.svg copy.svg
[2026-12-11 03:42:28 KST]
$ sha256sum photo.svg copy.svg
231bb260dc3384bfcd24043d306c226185ac56f53695ce20f41a8c6cce379937  photo.svg
231bb260dc3384bfcd24043d306c226185ac56f53695ce20f41a8c6cce379937  copy.svg
```

## 3. SQS 알림이 내 파일을 가리키는지 확인하기 {#event}

`receive-message`로 큐를 읽고, 스크립트의 `match_event`가 메시지 `Body`의 JSON을 풉니다. 설정 확인용 `s3:TestEvent`는 건너뜁니다. 실제 `Records` 안에서 출처가 `aws:s3`, 이벤트가 `ObjectCreated:Put`이고 **버킷 이름과 객체 키가 모두 이번 업로드와 일치할 때만** 통과합니다. 아래는 원본 메시지 전체가 아니라 그 필드를 골라 출력한 결과입니다.

```text
[2026-12-11 03:42:28 KST]
$ labaws sqs receive-message --queue-url http://127.0.0.1:4566/000000000000/floci-events-034801512ba74f08 --max-number-of-messages 10 --wait-time-seconds 2 --output json
[2026-12-11 03:42:28 KST]
$ match_event
s3:TestEvent: skip
source=aws:s3
event=ObjectCreated:Put
bucket=floci-photo-034801512ba74f08
key=photos/034801512ba74f08.svg
PASS: bucket + key match
```

큐가 잠시 비면 스크립트는 한 번에 2초씩 최대 5번 기다립니다. 테스트 이벤트만 받거나 끝내 일치하지 않으면 실패입니다. 이때는 큐가 비었다는 사실보다 **알림을 먼저 설정했는지**, 1단계의 큐 ARN이 맞는지부터 보세요. 상태 확인부터 실패하면 터미널 A와 Floci 버전(`UP`, `2.6.0`)을 먼저 확인합니다.

## 4. 내 실습 자원만 정리하기 {#cleanup}

일치한 메시지를 처리한 뒤 `delete-message`로 지웁니다. 수신 핸들은 임시 파일로만 전달하며 출력하지 않습니다. 이어서 객체 → 빈 버킷 → 큐 순서로 지우고, 정확히 이번 이름의 버킷과 큐가 남았는지 조회합니다.

```text
[2026-12-11 03:42:28 KST]
$ labaws sqs delete-message --queue-url http://127.0.0.1:4566/000000000000/floci-events-034801512ba74f08 --receipt-handle file://receipt.txt
[2026-12-11 03:42:28 KST]
$ labaws s3api delete-object --bucket floci-photo-034801512ba74f08 --key photos/034801512ba74f08.svg
[2026-12-11 03:42:29 KST]
$ labaws s3api delete-bucket --bucket floci-photo-034801512ba74f08
[2026-12-11 03:42:29 KST]
$ labaws sqs delete-queue --queue-url http://127.0.0.1:4566/000000000000/floci-events-034801512ba74f08
[2026-12-11 03:42:29 KST]
$ bucket_count
[2026-12-11 03:42:29 KST]
$ queue_count
remaining bucket=0 queue=0
```

이 확인은 로컬 Floci의 **저장과 알림 전달**에 한정됩니다. 실제 AWS에 자원을 만들거나 큐 정책의 권한 집행을 시험하지 않았고, 다음은 [실습 2 · 썸네일 생성]({{< relref "lab-02-thumbnail.md#result" >}})와 [실습 3 · 권한 거부와 재처리]({{< relref "lab-03-retry.md#result" >}})입니다. [이 버전의 S3 알림 구현](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md) · [전체 실습 범위]({{< relref "aws-lab-scope.md#first-lab" >}})
