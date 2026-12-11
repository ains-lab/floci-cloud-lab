---
title: "실습 39 · 원본 버전에 보존 표시를 걸어 영구 삭제 막기"
description: "삭제를 시험할 때 키만 지우는 것과 특정 버전을 영구 삭제하는 것은 다릅니다. 재현용 버전에서 법적 보존 표시를 켜고 끈 두 결과를 비교합니다."
weight: 39
url: /lab-39-version-legal-hold.html
---

삭제를 시험할 때 키만 지우는 것과 특정 버전을 영구 삭제하는 것은 다릅니다. 재현용 버전에서 법적 보존 표시를 켜고 끈 두 결과를 비교합니다.

## 설계 선택과 호출 흐름 {#flow}

1. 일회용 `ObjectLockEnabledForBucket` 버킷에 원본을 넣고 `VersionId`를 보관합니다. 보존 기간은 설정하지 않습니다.
2. 해당 버전에 `PutObjectLegalHold(ON)`을 적용한 뒤 동일 버전의 `DeleteObject`를 시도합니다. 거부와 원본 읽기를 함께 확인합니다.
3. 생성한 버전에서만 `OFF`로 해제하고 같은 삭제를 다시 수행합니다. 버전 목록에서 실제로 사라졌는지 확인합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/39-version-legal-hold.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 39-version-legal-hold.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/39-version-legal-hold.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/39-version-legal-hold.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 11:52:43 KST] GET /_floci/health
observed: AccessDenied
RESULT: specific-version delete denied while ON; original readable
PASS: same version removed after explicit release of the legal hold
observed: 404
CLEAN: released version and disposable bucket absent
```

## 결과 읽기와 정리 {#cleanup}

같은 로컬 실습 주체가 보존 표시를 해제할 수 있는 사례입니다. 운영 보존 정책이나 규정 준수 인증, 보존 기간 만료, 관리 권한 분리는 검증하지 않았습니다. 일반 키 삭제로 생기는 삭제 표시와도 구분하세요.

**이해 확인:** 보존 표시가 켜져 있어도 기본 GET이 항상 보인다는 뜻일까요? 아닙니다. 보호 대상은 지정한 객체 버전입니다. 기본 조회의 삭제 표시는 29번과 별개의 동작입니다.

Floci 2.6.0 구현 문서: [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md)
