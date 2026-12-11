---
title: "실습 27 · 같은 사진 바이트를 해시 주소 하나로 보관하기"
description: "파일명이 달라도 내용이 같으면 같은 저장 키를 계산합니다. 한 바이트가 다른 파일은 별도 객체가 되는지 확인합니다."
weight: 27
url: /lab-27-content-addressed.html
---

파일명이 달라도 내용이 같으면 같은 저장 키를 계산합니다. 한 바이트가 다른 파일은 별도 객체가 되는지 확인합니다.

## 설계 선택과 호출 흐름 {#flow}

1. 수집기가 내용의 SHA-256으로 S3 키를 만듭니다. 파일명이나 ETag를 콘텐츠 해시로 사용하지 않습니다.
2. `PutObject(IfNoneMatch="*")`로 없는 키만 만듭니다. 이름만 바꾼 같은 본문은 충돌, 내용이 바뀐 입력은 새 키여야 합니다.
3. `ListObjectsV2`로 정확한 두 키를 찾고 두 번의 `GetObject`로 해시와 원문을 함께 대조합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-writes.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/27-content-addressed.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 27-content-addressed.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/27-content-addressed.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/27-content-addressed.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 11:35:19 KST] GET /_floci/health
RESULT: original=created, copy=exists, changed=created; 2 keys for 3 inputs
PASS: both stored byte sequences match their content-addressed keys
observed: 404
CLEAN: bucket and both objects absent
```

## 결과 읽기와 정리 {#cleanup}

동일 바이트에 대한 재사용을 확인했습니다. 보기에 같은 이미지의 인코딩이 다르면 키도 달라집니다. 사용자별 소유권, 참조 수, 미참조 객체 회수는 별도 설계가 필요합니다.

**이해 확인:** ETag를 직접 SHA-256으로 취급해도 될까요? 아닙니다. 이 패턴에서는 생산자와 검증자가 같은 바이트의 SHA-256을 명시적으로 계산합니다.

Floci 2.6.0 구현 문서: [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md)
