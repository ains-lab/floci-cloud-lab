---
title: "실습 57 · 삭제한 문서가 벡터 검색에 남지 않게 하기"
description: "원본 파일만 지운 직후와 삭제 알림을 처리한 직후에 같은 벡터 검색을 실행합니다. 지운 문서의 두 조각이 사라지고 이웃 문서는 남는지 확인합니다."
weight: 57
url: /lab-57-vector-delete.html
---

원본 파일만 지운 직후와 삭제 알림을 처리한 직후에 같은 벡터 검색을 실행합니다. 지운 문서의 두 조각이 사라지고 이웃 문서는 남는지 확인합니다.

## 설계 선택과 호출 흐름 {#flow}

**AWS 사례:** [문서 업로드부터 삭제까지 색인을 동기화하는 구성, AWS Storage Blog · 2026-11-20](https://aws.amazon.com/blogs/storage/build-cost-effective-semantic-search-for-documents-stored-in-amazon-s3/). AWS 예제는 S3 삭제 알림을 SQS로 받고 작업 함수가 해당 문서의 모든 벡터를 정리합니다. 여기서는 삭제 경로만 재현합니다.

1. 두 문서에서 조각 세 개를 색인합니다. 각 문서의 조각 키 목록은 별도 S3 객체에 보관합니다. 질의를 고정해 검색 결과가 달라지는 원인을 분리합니다.
2. 첫 문서를 삭제합니다. 원본은 이미 없지만 삭제 알림을 처리하기 전에는 그 문서의 두 조각이 검색됩니다.
3. SQS에서 받은 실제 S3 이벤트의 종류·버킷·키를 확인합니다. 해당 문서의 목록을 읽어 `DeleteVectors`로 지운 뒤 같은 검색을 반복합니다. 다른 문서와 그 원본은 그대로여야 합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_DeleteVectors.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/57-vector-delete.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 57-vector-delete.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/57-vector-delete.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/57-vector-delete.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 21:36:35 KST] GET /_floci/health
observed: 404
observed: vector keys ['docs/a#0', 'docs/a#1', 'docs/b#0']
observed: vector keys ['docs/b#0']
RESULT: source a absent; before consumer: a#0,a#1,b#0; after consumer: b#0
PASS: delete event removed both chunks; unrelated source and vector survived
observed: NotFoundException
observed: 404
CLEAN: queue, source bucket and vector bucket absent
```

## 결과 읽기와 정리 {#cleanup}

일반 S3 버킷과 S3 Vectors는 별도 저장소입니다. 고정된 2차원 시험 벡터를 사용했으므로 텍스트 임베딩의 정확도·지연은 측정하지 않았습니다. 작업자는 Lambda 대신 한 번 실행하는 Python 코드입니다. 실제 AWS에서는 큐 정책으로 해당 버킷의 알림 전송을 허용하고 작업자 역할에는 필요한 읽기·삭제 권한만 부여해야 합니다. 이 실습은 그 권한을 검증하지 않습니다. 이 예는 같은 키의 동시 재업로드를 다루지 않으므로 운영에서는 버전이나 이벤트 순서를 검사해야 합니다.

**이해 확인:** 문서 삭제 요청의 성공 응답을 검색에서도 즉시 사라졌다는 뜻으로 써도 될까요? 아니요. 검색 차단이 즉시 필요하면 비동기 삭제가 끝나기 전의 조회도 제어해야 합니다.

Floci 2.6.0 구현 문서: [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md), [s3vectors](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3vectors.md), [sqs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md)
