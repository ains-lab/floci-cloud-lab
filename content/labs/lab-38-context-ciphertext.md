---
title: "실습 38 · 암호문을 만든 앨범에서만 복호화하기"
description: "KMS로 작은 사진 메모를 암호화하고 S3에는 암호문만 씁니다. 같은 키와 바이트라도 앨범 문맥이 다르면 복호화가 거부되는지 확인합니다."
weight: 38
url: /lab-38-context-ciphertext.html
---

KMS로 작은 사진 메모를 암호화하고 S3에는 암호문만 씁니다. 같은 키와 바이트라도 앨범 문맥이 다르면 복호화가 거부되는지 확인합니다.

## 설계 선택과 호출 흐름 {#flow}

1. 생산자는 `Encrypt` 호출에 비밀이 아닌 앨범 ID를 `EncryptionContext`로 전달합니다. `PutObject`에는 반환된 암호문만 넣습니다.
2. 소비자는 `GetObject`로 받은 암호문을 다른 앨범 문맥으로 먼저 `Decrypt`합니다. 이 호출이 실패해야 합니다.
3. 원래 문맥을 넣고 다시 복호화해 최초의 합성 바이트와 비교합니다. 평문·암호문 본문은 출력하지 않습니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/kms/latest/developerguide/encrypt_context.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/38-context-ciphertext.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 38-context-ciphertext.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/38-context-ciphertext.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/38-context-ciphertext.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 11:51:25 KST] GET /_floci/health
observed: InvalidCiphertextException
PASS: same S3 ciphertext rejected with winter context, recovered original with spring context
observed: 404
CLEAN: object and bucket absent; local KMS key scheduled for deletion, not erased
```

## 결과 읽기와 정리 {#cleanup}

작은 합성 메모를 직접 암호화한 사례입니다. 실제 대형 사진은 데이터 키를 쓰는 봉투 암호화나 S3 관리 암호화를 검토합니다. 문맥은 비밀이 아니며 IAM 인가를 대체하지 않습니다. 키 정리는 삭제 완료가 아닌 7일 후 삭제 예약입니다.

**이해 확인:** 키와 암호문이 같으면 다른 앨범에서도 열릴까요? 이 경우 인증된 문맥까지 같아야 복호화됩니다.

Floci 2.6.0 구현 문서: [kms](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/kms.md), [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md)
