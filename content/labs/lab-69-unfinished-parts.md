---
title: "실습 69 · 객체 목록에 보이지 않는 미완료 업로드 정리"
description: "완성 파일과 업로드 조각이 함께 있는 버킷을 두 종류의 목록으로 조사합니다."
weight: 69
url: /lab-69-unfinished-parts.html
---

완성 파일과 업로드 조각이 함께 있는 버킷을 두 종류의 목록으로 조사합니다.

## 설계 선택과 호출 흐름 {#flow}

**SAA-C03 4.1 · 자체 연습문제**

완료된 파일은 유지해야 하는데 업로더가 중간에 종료되어 부품 저장 비용이 쌓입니다. 알맞은 두 조치는?

- A. 완성 객체를 모두 만료시킨다.
- B. 미완료 업로드 목록과 해당 업로드의 부품 목록을 본다.
- C. 확인한 미완료 업로드 ID를 중단한다.
- D. 버킷을 공개로 바꾼다.
- E. 일반 객체 목록이 비었으면 아무것도 하지 않는다.

**정답: B, C.** 업로드 부품은 완성 객체 목록과 별도로 존재합니다. 완료 파일 삭제·공개 설정은 문제를 해결하지 못합니다. 반복 정리는 미완료 멀티파트 전용 수명 주기 규칙으로 자동화할 수 있습니다.

**실행에서 볼 것:** 같은 버킷에서 객체 목록과 부품 크기를 읽습니다. 미완료 업로드만 중단하고, 이미 있던 완료 파일을 다시 다운로드합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AmazonS3/latest/userguide/abort-mpu.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/69-unfinished-parts.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 69-unfinished-parts.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/69-unfinished-parts.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/69-unfinished-parts.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 22:07:14 KST] GET /_floci/health
RESULT: object listing showed done only; unfinished part size 17 bytes; pending uploads 1 -> 0
PASS: abort removed the upload; previously published bytes remained unchanged
observed: 404
CLEAN: object removed and bucket absent
```

## 결과 읽기와 정리 {#cleanup}

여기서는 명시적 Abort 호출의 효과를 검증했습니다. 자동 규칙의 날짜 경과나 청구액은 실측하지 않았습니다. 진행 중인 정상 업로드를 삭제하지 않도록 작업 ID·경과 시간·재개 정책을 확인해야 합니다.

**이해 확인:** 완료된 다른 파일까지 지우지 않았다는 증거는? 중단 후에도 내려받은 바이트가 원본과 일치하는지 확인하세요.

Floci 2.6.0 구현 문서: [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md)
