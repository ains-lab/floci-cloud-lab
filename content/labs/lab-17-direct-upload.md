---
title: "실습 17 · 사진 업로드를 앱 서버가 중계하지 않게 하기"
description: "앱 서버는 업로드할 위치와 시간을 정하고, 클라이언트는 그 URL로 사진을 보냅니다. URL 발급만으로 파일이 생기는지부터 확인합니다."
weight: 17
url: /lab-17-direct-upload.html
---

앱 서버는 업로드할 위치와 시간을 정하고, 클라이언트는 그 URL로 사진을 보냅니다. URL 발급만으로 파일이 생기는지부터 확인합니다.

## 어떤 API를 왜 연결할까? {#flow}

**선택 기준:** 파일이 커질수록 앱 서버에서 한번 받은 뒤 다시 S3로 보내는 대신, 권한을 결정하는 일과 바이트를 받는 일을 분리할 수 있습니다.

| 담당 | 호출 | 성공을 판단하는 값 |
|---|---|---|
| 서버 역할의 SDK | `generate_presigned_url(put_object)`, 60초, 고유한 키와 `ContentType` | 서명은 로컬 계산. 직후 `HeadObject`는 아직 404 |
| 업로더 | 발급된 URL에 일반 HTTP `PUT` | SDK나 별도 키를 사용하지 않은 HTTP 200 |
| 검증자 | 같은 키의 `GetObject` | 업로드한 SVG와 본문 바이트·콘텐츠 유형 일치 |

실습에서는 한 프로세스가 세 역할을 차례로 맡습니다. HTTP 요청은 실제로 Floci에 도착하며, 서명된 URL은 화면이나 로그에 남기지 않습니다.

**운영 참고:** [AWS 설명 · 사전 서명 URL을 이용한 업로드](https://docs.aws.amazon.com/AmazonS3/latest/userguide/PresignedUrlUploadObject.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/17-direct-upload.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 17-direct-upload.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/17-direct-upload.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/17-direct-upload.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 06:03:29 KST] GET /_floci/health
[2026-12-11 06:03:29 KST] generate_presigned_url PutObject; ExpiresIn=60; URL omitted
observed: 404
RESULT: URL issued; target object still absent
[2026-12-11 06:03:29 KST] HTTP PUT to local S3; signed query omitted
RESULT: HTTP 200 bytes= 95 sha256= 63051ad592a1ca08aa3d576b99329626f6e7369d8e21caf2903e6a9dcf23b7cf
PASS: plain HTTP uploader stored the exact bytes at the issued key
observed: 404
CLEAN: uploaded object removed and bucket absent
```

## 결과 읽기와 정리 {#cleanup}

전용 객체와 버킷을 삭제했습니다. 실제 앱에서는 URL 자체를 사용할 수 있는 권한으로 보고 공유하거나 로그에 남기지 않습니다. 실제 AWS의 서명 만료·권한 거부, 브라우저 CORS는 여기서 검증하지 않았습니다. URL 만료는 이미 업로드한 파일을 삭제하는 기능도 아닙니다.

**이해 확인:** 업로드 화면에서 URL을 받았는데 파일이 없다면? 발급 시각이 아니라 **클라이언트의 PUT 응답**과 **같은 키의 조회 결과**부터 비교하세요.

Floci 2.6.0 구현 문서: [S3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md)
