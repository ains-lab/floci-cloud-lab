---
title: "실습 28 · 나눠 올린 사진은 언제 한 객체가 될까?"
description: "두 조각을 보낸 뒤 완료하는 경우와 중단하는 경우를 비교합니다. 조각 접수가 곧바로 내려받을 수 있는 객체를 뜻하지는 않습니다."
weight: 28
url: /lab-28-multipart-commit.html
---

두 조각을 보낸 뒤 완료하는 경우와 중단하는 경우를 비교합니다. 조각 접수가 곧바로 내려받을 수 있는 객체를 뜻하지는 않습니다.

## 설계 선택과 호출 흐름 {#flow}

1. 업로더가 `CreateMultipartUpload`로 전송을 열고, 뒤쪽 조각부터 `UploadPart`로 보냅니다. 입력은 첫 조각 5 MiB와 짧은 꼬리입니다.
2. `HeadObject`가 아직 404인지 확인한 뒤 조각 번호·ETag를 번호순으로 `CompleteMultipartUpload`에 전달합니다. `GetObject`로 두 조각이 순서대로 이어졌는지 확인합니다.
3. 두 번째 키는 한 조각을 보낸 뒤 `AbortMultipartUpload`로 취소합니다. 완성 객체도 진행 중 전송도 없어야 합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/28-multipart-commit.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 28-multipart-commit.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/28-multipart-commit.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/28-multipart-commit.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 11:37:41 KST] GET /_floci/health
observed: 404
observed: 404
RESULT: reverse upload order; completed object equals part 1 + part 2, bytes= 5242889
PASS: committed object readable; aborted key absent and no pending upload
observed: 404
CLEAN: multipart sessions, object and bucket absent
```

## 결과 읽기와 정리 {#cleanup}

병렬 처리량·실제 네트워크 중단은 측정하지 않았습니다. 실제 운영에서는 미완료 전송이 장기간 남지 않도록 중단 정책도 설정합니다.

**이해 확인:** 조각의 전송 순서가 최종 바이트 순서일까요? 아닙니다. 조각 번호와 완료 요청에서 지정한 목록이 기준입니다.

Floci 2.6.0 구현 문서: [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md)
