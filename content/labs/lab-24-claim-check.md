---
title: "실습 24 · 큐에는 사진 대신 보관 위치를 보내기"
description: "메시지 크기가 사진 크기에 따라 커지지 않도록 본문은 S3에, 사진을 찾을 표는 SQS에 둡니다. 소비자가 버킷·키·해시로 같은 바이트를 찾는지 검사합니다."
weight: 24
url: /lab-24-claim-check.html
---

메시지 크기가 사진 크기에 따라 커지지 않도록 본문은 S3에, 사진을 찾을 표는 SQS에 둡니다. 소비자가 버킷·키·해시로 같은 바이트를 찾는지 검사합니다.

## 설계 선택과 호출 흐름 {#flow}

1. 생산자는 합성 사진 자료를 S3 `PutObject`로 보낸 뒤 버킷·키·SHA-256만 JSON에 씁니다.
2. `SendMessage`와 `ReceiveMessage` 사이를 지난 작은 표를 해석합니다. 입력과 표의 바이트 수를 각각 잽니다.
3. 소비자는 표가 가리키는 객체를 `GetObject`로 읽고 길이와 해시를 확인한 뒤에만 메시지를 지웁니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-managing-large-messages.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/24-claim-check.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 24-claim-check.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/24-claim-check.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/24-claim-check.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 11:33:04 KST] GET /_floci/health
RESULT: queue body=135 bytes; S3 payload=851968 bytes
PASS: pointer resolved to original bytes; payload still exists after queue acknowledgement
observed: 404
CLEAN: object bucket and queue absent
```

## 결과 읽기와 정리 {#cleanup}

직접 만든 참조 형식을 사용했으며 AWS Extended Client 라이브러리를 실행하지 않았습니다. 정리 시점보다 소비가 늦어지면 참조가 끊길 수 있으므로 운영에서는 객체 보존 기간과 큐 재시도 기간을 함께 정합니다.

**이해 확인:** 큐의 메시지를 지우면 S3 본문도 사라질까요? 두 자원의 수명은 별개입니다. 이 실습에서도 메시지를 확인한 뒤 객체가 남아 있는지 검사합니다.

Floci 2.6.0 구현 문서: [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md), [sqs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md)
