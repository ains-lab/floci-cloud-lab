---
title: "실습 2 · Lambda로 사진을 줄여 S3에 저장하기"
linkTitle: "실습 2 · Lambda 썸네일"
description: SQS 알림을 읽어 함수를 호출하고, S3에 저장된 썸네일의 크기와 픽셀을 원본과 대조합니다.
weight: 2
url: /lab-02-thumbnail.html
---

[실습 1]({{< relref "lab-01-s3-sqs.md#event" >}})에서는 사진의 위치를 알리는 메시지까지 받았습니다. 이번에는 그 위치에 있는 원본을 읽어 **새 파일**을 만드는 함수를 호출합니다. 함수의 응답이 아니라 **S3에서 다시 내려받은 PNG**가 판정 대상입니다.

[![S3의 원본 업로드 알림을 받은 실습 스크립트가 Lambda를 호출한다. 함수는 photos/에서 사진을 읽고 축소본을 thumbs/에 쓰며, 스크립트는 S3에서 결과를 다시 읽는다.](images/lab02-flow.svg)](images/lab02-flow.svg)

그림은 처리 순서를 설명하는 Archify 도식입니다. [그림 확대](images/lab02-flow.svg) · [실제 실행 결과](#result)

## 어디에서 무엇을 실행하나? {#run}

기존 `aws-lab`은 실습 1의 구성 그대로 둡니다. 이 실습은 **별도 일회용 Linux VM** 안에서 Floci 2.6.0의 [프로세스 실행기](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/lambda.md#process-executor)를 사용합니다. 이 실행기는 함수 코드를 Floci와 같은 OS 사용자로 실행하므로 개인 계정이나 운영 서버에서는 따라 하지 마세요. VM에 AWS 프로필·kubeconfig·호스트 디렉터리를 연결하지 않습니다.

1. VM에 Floci 2.6.0 네이티브 실행 파일과 Python 3.11, `boto3==1.40.60`, Pillow(9.1 이상), 아래 두 실습 파일을 미리 넣습니다. 오래된 boto3에는 실습 3에서 쓸 `start_message_move_task`가 없습니다. [Floci 공식 설치 문서](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/getting-started/installation.md#native-binary)에 릴리스 파일과 체크섬 검증 방법이 있습니다. 준비가 끝나면 VM 네트워크는 루프백만 남깁니다.

다음은 **새 Debian 12 x86_64 VM을 준비할 때** 쓸 명령입니다. 패키지 설치만 관리자 권한으로 하고, 나머지는 일반 사용자로 실행하세요. 네트워크를 끄기 전에 실습 파일 두 개도 VM에 복사합니다. 실행 바이너리의 해시는 [Floci 2.6.0 릴리스](https://github.com/floci-io/floci/releases/tag/2.6.0)와 대조했습니다.

```bash
sudo apt-get update && sudo apt-get install -y curl python3-venv
mkdir -p "$HOME/photo-lab" && cd "$HOME/photo-lab"
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60' 'Pillow>=9.1,<13'
curl -fL -o floci-aws https://github.com/floci-io/floci/releases/download/2.6.0/floci-aws-linux-amd64
printf '%s  %s\n' 73f3dbc59ce5e9f20adf1661cf54efb0ae5cb942b6012343ba9178b4b8baf0e4 floci-aws | sha256sum -c - && chmod +x floci-aws
```

2. VM의 네트워크 어댑터를 분리한 뒤 VM 콘솔에서 진행합니다. 첫 터미널에서 아래 환경을 설정하고 Floci를 실행합니다. `PATH`의 `python3`에서 `boto3`와 `PIL`을 가져올 수 있어야 함수에서도 같은 패키지를 찾습니다.

```bash
cd "$HOME/photo-lab" && . .venv/bin/activate
export QUARKUS_HTTP_HOST=127.0.0.1 FLOCI_BASE_URL=http://127.0.0.1:4566
export FLOCI_STORAGE_PERSISTENT_PATH="$(mktemp -d)"
export FLOCI_SERVICES_LAMBDA_EXECUTOR=process FLOCI_SERVICES_IAM_ENFORCEMENT_ENABLED=true
./floci-aws
```

3. [실습 스크립트](labs/photo-runtime/lab.py)와 [함수 파일](labs/photo-runtime/bootstrap)을 같은 디렉터리에 각각 `lab.py`, `bootstrap`으로 미리 저장합니다(위 예에서는 `$HOME/photo-lab`). VM의 두 번째 터미널에서 실행합니다. **한 번 실행하면 실습 2, 실습 3, 자원 정리 순으로 진행합니다.**

```bash
cd "$HOME/photo-lab" && . .venv/bin/activate
chmod +x bootstrap
python3 lab.py
```

## 실습에 사용한 스크립트 {#scripts}

`lab.py`는 실습 2와 3을 함께 실행합니다. `=== LAB 2 ===`부터 읽으면 알림을 받은 뒤 함수를 호출하는 순서를 볼 수 있습니다.

{{< lab-script "photo-runtime/lab.py" "실습 2·3을 차례로 실행하고 결과를 검증하는 코드" >}}

{{< lab-script "photo-runtime/bootstrap" "Lambda가 원본 사진을 읽어 썸네일을 만드는 코드" >}}

## 무엇을 확인하나? {#verify}

- 원본은 `photos/first.png`입니다. S3 알림 규칙은 `photos/`만 보므로 `thumbs/`에 결과를 쓸 때 다시 함수를 부르지 않습니다.
- 스크립트가 SQS에서 알림을 읽고 동기식 `Invoke`로 전달합니다. SQS와 Lambda의 **자동 이벤트 소스 매핑**을 사용하는 실습은 아닙니다.
- 함수는 원본의 가로·세로 비율을 유지합니다. `128 × 80` 원본이라면 결과는 `32 × 20`이어야 하며, 다운로드한 PNG의 모든 RGB 픽셀을 예상 축소본과 비교합니다.

## 실제 실행: 함수의 응답과 S3의 파일 {#result}

2026-12-11 KST, 루프백만 있는 Debian VM에서 실습했습니다. `first.png`는 개인 사진 대신 스크립트로 만든 색상 패턴입니다. 아래는 [실습 2·3 연속 실행 기록](labs/photo-runtime/run.txt)에서 발췌한 **호출 직전 시각, boto3 호출, 실제 출력**입니다. `<Payload>` 등은 입력 본문 대신 출력한 표시입니다.

```text
=== LAB 2 ===
[2026-12-11 04:43:13 KST] put_object(Bucket='floci-photo-9dad9c6c2a2b', Key='photos/first.png', Body=<Body>, ContentType='image/png')
```

```text
QUEUE EVENT photos/first.png queue=floci-photo-9dad9c6c2a2b
[2026-12-11 04:43:13 KST] invoke(FunctionName='floci-photo-9dad9c6c2a2b', Payload=<Payload>)
LAMBDA 200 OK thumbs/first.png
[2026-12-11 04:43:26 KST] get_object(Bucket='floci-photo-9dad9c6c2a2b', Key='thumbs/first.png')
PNG photos/first.png 128x80 -> thumbs/first.png 32x20; pixels match
```

`LAMBDA 200 OK`는 함수 호출의 결과입니다. 마지막 줄은 별개의 검사입니다. 스크립트가 S3에서 `thumbs/first.png`를 받아 PNG를 열고 크기와 모든 RGB 픽셀을 예상한 축소본과 대조했습니다. 일치한 뒤에야 큐에서 메시지를 삭제했습니다.

같은 VM에서 [실습 3 · 읽기 권한을 거부하면 어디서 멈출까?]({{< relref "lab-03-retry.md#result" >}})로 이어집니다. 두 실습이 끝나면 이번 자원만 지웁니다.
