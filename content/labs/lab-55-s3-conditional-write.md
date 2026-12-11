---
title: "실습 55 · S3 조건부 쓰기: 공유 파일에서 다른 편집자의 변경 지키기"
description: "두 편집자가 같은 파일을 읽고 서로 다른 내용을 덧붙입니다. 아무 조건 없이 저장하는 경우와 마지막으로 본 ETag가 일치할 때만 저장하는 경우를 비교합니다."
weight: 55
url: /lab-55-s3-conditional-write.html
---

두 편집자가 같은 파일을 읽고 서로 다른 내용을 덧붙입니다. 아무 조건 없이 저장하는 경우와 마지막으로 본 ETag가 일치할 때만 저장하는 경우를 비교합니다.

## 설계 선택과 호출 흐름 {#flow}

**선택 기준:** 작은 목록이나 배포 설정처럼 한 S3 객체를 여러 작업자가 고치고 충돌이 드물다면, 별도 잠금 서비스 없이 읽은 시점의 `ETag`를 `IfMatch`에 넣어 저장할 수 있습니다. 여러 키를 한꺼번에 바꿔야 하거나 충돌이 잦다면 이 방법만으로는 부족합니다.

1. 두 클라이언트가 `base`와 같은 ETag를 읽습니다. 먼저 A가 `base+A`를 씁니다. 대조군에서 B가 예전 내용을 바탕으로 `base+B`를 쓰면 A의 변경이 사라집니다.
2. 별도 키에서 같은 순서를 반복하되 두 쓰기에 각각 읽어 둔 ETag를 보냅니다. 오래된 ETag를 보낸 B의 요청이 HTTP 412인지, 새 조회에서 A의 내용이 그대로인지 봅니다.
3. B가 새 본문에 자기 변경을 다시 적용하고 새 ETag로 재시도합니다. 세 번째 클라이언트가 읽은 최종 바이트를 판정합니다.

**질문의 출처:** [Simon Willison의 X 게시물](https://x.com/simonw/status/1861219014577659948)은 S3에서 마지막으로 읽은 뒤 객체가 바뀌었는지 검사하는 기능을 소개합니다. [작성자의 상세 설명](https://simonwillison.net/2024/Nov/26/s3-conditional-writes/)과 아래 AWS의 조건부 쓰기 명세를 대조했습니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-writes.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/55-s3-conditional-write.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 55-s3-conditional-write.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/55-s3-conditional-write.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/55-s3-conditional-write.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 13:22:20 KST] GET /_floci/health
RESULT: unguarded stale write accepted; stored base+B
observed: stale write returned HTTP 412
RESULT: guarded stale write rejected; read/merge/retry stored base+A+B
PASS: final bytes checked for the control and the guarded object
observed: 404
CLEAN: both objects and the disposable bucket removed
```

## 결과 읽기와 정리 {#cleanup}

한 프로세스에서 호출 순서를 고정한 낡은 읽기 실험입니다. ETag는 여기서 내용 해시를 직접 계산하지 않고 S3가 준 식별값 그대로 사용합니다. 객체 하나에 대한 조건이지 다중 객체 트랜잭션이나 영구 잠금이 아닙니다.

**이해 확인:** HTTP 412가 나면 최신 ETag만 읽어 낡은 본문으로 다시 보내도 될까요? 아닙니다. 최신 내용도 읽어서 변경을 다시 적용해야 앞선 편집을 보존합니다.

Floci 2.6.0 구현 문서: [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md)
