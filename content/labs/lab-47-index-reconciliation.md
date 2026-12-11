---
title: "실습 47 · 놓친 변경을 원본과 색인의 대조로 복구하기"
description: "이벤트 기반 색인이 원본과 어긋날 때를 재현합니다. S3에는 있는데 색인에 없는 사진과, 색인에만 남은 사진을 구별해 고칩니다."
weight: 47
url: /lab-47-index-reconciliation.html
---

이벤트 기반 색인이 원본과 어긋날 때를 재현합니다. S3에는 있는데 색인에 없는 사진과, 색인에만 남은 사진을 구별해 고칩니다.

## 설계 선택과 호출 흐름 {#flow}

1. S3를 원본, DynamoDB를 검색용 색인으로 정합니다. 정상 행 하나를 두고 업로드 누락과 삭제 누락에 해당하는 차이를 의도적으로 만듭니다.
2. 대조 작업자가 `ListObjectsV2`와 `Scan` 결과에서 키 집합의 차이를 구합니다. 빠진 행에는 `PutItem`, 남은 행에는 `DeleteItem`을 적용합니다. 사진 자체는 수정하지 않습니다.
3. 같은 작업을 두 번째로 실행합니다. 두 저장소의 키가 일치하고 이번 쓰기 수가 0이어야 합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/47-index-reconciliation.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 47-index-reconciliation.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/47-index-reconciliation.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/47-index-reconciliation.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 12:03:48 KST] GET /_floci/health
RESULT: first pass added photos/new, removed photos/deleted; second pass performed zero writes
PASS: final index contains only the two authoritative photo keys
observed: 404
observed: ResourceNotFoundException
CLEAN: objects, bucket and index table absent
```

## 결과 읽기와 정리 {#cleanup}

알림을 끄거나 실제 이벤트를 유실시키지 않고 그 결과 상태를 구성했습니다. 작은 고정 자료 한 페이지가 대상입니다. 운영에서는 페이지 순회·동시 변경·유예 기간을 고려하고, 바로 삭제하기 전 재확인해야 합니다.

**이해 확인:** 원본과 색인이 다를 때 어느 쪽을 고칠까요? 업무상 기준을 먼저 정해야 합니다. 여기서는 S3가 원본이므로 색인만 복구합니다.

Floci 2.6.0 구현 문서: [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md), [dynamodb](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md)
