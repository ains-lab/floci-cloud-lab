---
title: "실습 16 · 최신 사진 목록을 지우지 않고 게시 버전 되돌리기"
description: "S3에는 봄·여름 표지 목록을 같은 키의 두 버전으로 저장합니다. 앱이 읽는 Parameter Store 값만 바꿔 여름 표지를 게시했다가 봄 표지로 되돌립니다."
weight: 16
url: /lab-16-release-pointer.html
---

S3에는 봄·여름 표지 목록을 같은 키의 두 버전으로 저장합니다. 앱이 읽는 Parameter Store 값만 바꿔 여름 표지를 게시했다가 봄 표지로 되돌립니다.

## 어떤 API를 왜 연결할까? {#flow}

**업로드와 게시는 다른 결정입니다.** S3가 보관하는 것은 `gallery/manifest.json`의 내용입니다. Parameter Store가 보관하는 것은 그 내용이 아니라 독자에게 보여 줄 S3 `VersionId` 하나입니다. `spring.png`와 `summer.png`는 JSON에 든 표지 이름이며 사진 파일 자체는 업로드하지 않습니다.

| 같은 순간에 두 독자가 읽는 법 | API 경로 | 어느 버전이 보이나? |
|---|---|---|
| 최신 파일을 보는 편집자 | `GetObject(Bucket, Key)` | 마지막으로 업로드한 S3 버전 |
| 게시본을 보는 앱 | `GetParameter` → 그 값으로 `GetObject(..., VersionId=값)` | 운영자가 선택한 S3 버전 |

먼저 봄 표지를 게시한 뒤 여름 표지를 업로드합니다. 그다음 Parameter Store의 값을 여름 버전으로 바꿔 게시하고, 다시 봄 버전으로 바꿉니다. **SSM의 `Version`**은 설정을 몇 번째로 썼는지, **S3의 `VersionId`**는 특정 객체 내용을 가리킵니다. 둘을 혼동하지 않도록 각 단계에서 내용도 함께 읽습니다.

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/16-release-pointer.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 16-release-pointer.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/16-release-pointer.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/16-release-pointer.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 05:58:39 KST] GET /_floci/health
RESULT: after upload: selected=spring.png; latest=summer.png
RESULT: after publish: selected=summer.png; parameter revision=2
[2026-12-11 05:58:40 KST] list_object_versions {"Bucket": "photo-26435dbb4cce", "Prefix": "gallery/manifest.json"}
RESULT: after rollback: selected=spring.png; latest=summer.png; object versions=2; parameter revision=3
PASS: rollback changed the selected version without rewriting or deleting the latest object
observed: ParameterNotFound
observed: 404
CLEAN: both object versions removed; parameter and bucket absent
```

## 결과 읽기와 정리 {#cleanup}

되돌린 뒤에도 버전을 지정하지 않은 읽기는 여름 표지를 돌려줬습니다. 반면 설정을 따르는 앱은 봄 표지를 읽었습니다. `ListObjectVersions`로 같은 키의 버전이 두 개이고 삭제 표시가 없다는 것도 확인했습니다. 정리할 때만 두 `VersionId`를 지정해 실제 버전을 삭제한 다음 파라미터와 버킷의 부재를 확인합니다. CDN 캐시, 여러 운영자의 동시 게시, 이미 응답을 받은 독자의 화면 갱신은 이 실습 범위 밖입니다.

**이해 확인:** 여름 파일을 올리기만 했는데 앱에서도 즉시 여름 표지가 보인다면 어디부터 점검할까요? 앱이 설정에서 읽은 `VersionId`를 `GetObject`에 실제로 넘기는지 확인하세요.

Floci 2.6.0 구현 문서: [S3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md) · [Parameter Store](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ssm.md)
