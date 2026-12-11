---
title: "실습 29 · 삭제된 사진을 재업로드 없이 복구하기"
description: "버전 관리 버킷에서 평소 방식으로 삭제하면 기본 읽기와 과거 버전 읽기의 결과가 갈립니다. 삭제 표시만 지운 뒤 같은 바이트가 다시 보이는지 확인합니다."
weight: 29
url: /lab-29-delete-marker.html
---

버전 관리 버킷에서 평소 방식으로 삭제하면 기본 읽기와 과거 버전 읽기의 결과가 갈립니다. 삭제 표시만 지운 뒤 같은 바이트가 다시 보이는지 확인합니다.

## 설계 선택과 호출 흐름 {#flow}

1. `PutBucketVersioning` 뒤 사진을 저장해 원본 `VersionId`를 보관합니다. 버전을 지정하지 않고 `DeleteObject`를 호출합니다.
2. 기본 `HeadObject`와 버전을 지정한 `GetObject`를 대조합니다. `ListObjectVersions`로 최신 삭제 표시의 키·ID를 확인합니다.
3. 운영자는 기록한 **표시의 버전 ID**만 지정해 삭제합니다. 새 `PutObject` 없이 기본 조회가 처음 버전과 같은지 봅니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ManagingDelMarkers.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/29-delete-marker.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 29-delete-marker.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/29-delete-marker.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/29-delete-marker.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 11:38:25 KST] GET /_floci/health
observed: 404
RESULT: default read absent while old version readable; removing latest marker exposed original
PASS: original VersionId and bytes restored without a second upload
observed: 404
CLEAN: version, marker and bucket absent
```

## 결과 읽기와 정리 {#cleanup}

일부러 만든 버킷과 합성 자료만 사용합니다. 데이터 버전을 영구 삭제하거나 수명 주기 정책으로 이미 정리한 데이터를 되살리는 방법은 아닙니다.

**이해 확인:** 원본의 버전 ID를 삭제 요청에 넣어야 하나요? 아닙니다. 복구할 때 지우는 것은 원본이 아니라 최신 삭제 표시입니다.

Floci 2.6.0 구현 문서: [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md)
