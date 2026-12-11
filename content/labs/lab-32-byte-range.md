---
title: "실습 32 · 번들에서 원하는 사진 바이트만 읽기"
description: "여러 미리보기를 이어 붙인 파일과 작은 오프셋 색인을 S3에 둡니다. 원하는 미리보기 한 장에 해당하는 범위만 내려받습니다."
weight: 32
url: /lab-32-byte-range.html
---

여러 미리보기를 이어 붙인 파일과 작은 오프셋 색인을 S3에 둡니다. 원하는 미리보기 한 장에 해당하는 범위만 내려받습니다.

## 설계 선택과 호출 흐름 {#flow}

1. 패킹 작업자가 바이트 단위 시작점과 길이를 계산해 색인을 만듭니다.
2. 소비자는 색인에서 항목을 찾아 `GetObject(Range=bytes=start-end)`를 호출합니다. 마지막 위치는 포함하므로 `start+length-1`입니다.
3. 전체 길이는 `HeadObject`로, 부분 읽기는 HTTP 206·`ContentRange`·실제 응답 바이트로 따로 확인합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AmazonS3/latest/userguide/optimizing-performance-guidelines.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/32-byte-range.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 32-byte-range.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/32-byte-range.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/32-byte-range.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 11:41:45 KST] GET /_floci/health
RESULT: HTTP 206, Content-Range=bytes 11-18/33; returned=8 bytes
PASS: selected slice equals portrait, excludes cover and poster
observed: 404
CLEAN: bundle, index and bucket absent
```

## 결과 읽기와 정리 {#cleanup}

성능 비교가 아니라 반환 범위 검증입니다. 고정된 한 번들의 색인만 읽습니다. 운영에서 번들을 바꾼다면 색인에도 같은 객체 버전을 묶어야 잘못된 위치를 읽지 않습니다.

**이해 확인:** 길이 8인 조각의 끝 위치는 시작점보다 8 큰 값일까요? 아닙니다. 범위의 양 끝을 포함하므로 7 큰 값입니다.

Floci 2.6.0 구현 문서: [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md)
