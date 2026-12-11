---
title: "실습 44 · 처리 접수와 완료를 작업 ID로 분리하기"
description: "사진 분석 요청을 접수한 시점과 결과가 나온 시점을 구분합니다. 호출자는 같은 작업 ID로 상태를 조회하고 작업자만 큐를 읽습니다."
weight: 44
url: /lab-44-async-job.html
---

사진 분석 요청을 접수한 시점과 결과가 나온 시점을 구분합니다. 호출자는 같은 작업 ID로 상태를 조회하고 작업자만 큐를 읽습니다.

## 설계 선택과 호출 흐름 {#flow}

1. 접수 함수는 `PutItem`으로 `queued` 상태를 저장하고 `SendMessage` 뒤에 작업 ID를 반환합니다. 호출자가 이때 조회하면 결과는 없습니다.
2. 작업자는 `ReceiveMessage`로 해당 작업을 가져와 `running`을 기록합니다. 합성 사진 자료의 바이트 수를 계산한 뒤 `done`과 결과를 함께 씁니다.
3. 호출자가 같은 키로 상태를 재조회해 입력 바이트 수를 대조합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/prescriptive-guidance/latest/patterns/process-events-asynchronously-with-amazon-api-gateway-amazon-sqs-and-aws-fargate.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/44-async-job.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 44-async-job.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/44-async-job.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/44-async-job.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 12:01:44 KST] GET /_floci/health
RESULT: accepted job had no result; observed queued, running, done
PASS: final result for the same job ID matches the submitted payload size
observed: ResourceNotFoundException
CLEAN: jobs table and worker queue absent
```

## 결과 읽기와 정리 {#cleanup}

접수·작업자·조회 역할은 한 Python 프로세스의 함수로 재현했습니다. 실제 HTTP 202나 API Gateway를 배포한 것은 아닙니다. 두 저장소에 쓰는 접수 단계의 실패는 23번 아웃박스, 중복 처리는 13번에서 별도로 다룹니다.

**이해 확인:** 작업 ID가 돌아오면 분석까지 끝난 걸까요? ID는 조회할 주소입니다. 완료 상태와 결과를 따로 확인해야 합니다.

Floci 2.6.0 구현 문서: [dynamodb](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md), [sqs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md)
