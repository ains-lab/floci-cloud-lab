---
title: "실습 36 · 이벤트 원본을 바꾸지 않고 작업 큐의 스키마 바꾸기"
description: "사진 준비 이벤트 하나를 감사 큐와 크기 조정 큐에 보냅니다. 감사 큐는 원본을 보관하고 작업 큐는 사진 ID와 너비를 자기 필드명으로 받습니다."
weight: 36
url: /lab-36-event-schema-adapter.html
---

사진 준비 이벤트 하나를 감사 큐와 크기 조정 큐에 보냅니다. 감사 큐는 원본을 보관하고 작업 큐는 사진 ID와 너비를 자기 필드명으로 받습니다.

## 설계 선택과 호출 흐름 {#flow}

1. `CreateEventBus`와 `PutRule`로 `source=photo.lab`, `detail-type=PhotoReady`를 받는 규칙을 만듭니다. `PutTargets`에서 `audit` 큐는 입력 설정을 생략합니다. 이 큐에 도착하는 전체 이벤트가 대조군입니다.
2. `resize` 타깃의 `InputTransformer.InputPathsMap`에 `id → $.detail.photoId`, `width → $.detail.previewWidth`를 지정합니다. `InputTemplate`은 `{"schema":"resize.v1","asset":<id>,"width":<width>}`입니다. 값 자리의 숫자를 문자열로 감싸지 않습니다.
3. `PutEvents`로 너비 320과 앨범 `demo`를 담은 이벤트 한 건을 보냅니다. `ReceiveMessage`로 원본의 ID를 접수 ID와 맞춘 뒤 `resize` 본문 전체를 예상 객체와 비교합니다. `album`과 이벤트 봉투는 원본에만 남고 `asset`과 숫자 `width`는 원본 값과 같아야 합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-transform-target-input.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/36-event-schema-adapter.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 36-event-schema-adapter.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/36-event-schema-adapter.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/36-event-schema-adapter.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 11:49:51 KST] GET /_floci/health
RESULT: audit.detail={'photoId': 'photo-54464897d452', 'previewWidth': 320, 'album': 'demo'}; resize={'schema': 'resize.v1', 'asset': 'photo-54464897d452', 'width': 320}
observed: ResourceNotFoundException
PASS: 같은 사진의 원본과 세 필드짜리 작업 메시지를 서로 다른 큐에서 확인했습니다
CLEAN: 타깃 해제, 전용 버스와 두 큐 없음
```

## 결과 읽기와 정리 {#cleanup}

변환은 규칙의 타깃별 설정입니다. `PutEvents`의 성공은 접수를 뜻할 뿐 변환 성공이나 큐 도착을 보장하지 않습니다. 이 예제는 존재하는 단순 JSON 경로만 사용하며, 필드 누락·형식 변경을 보정하거나 운영 권한·재시도를 검증하지 않습니다.

**이해 확인:** 새 소비자가 `asset`을 요구하면 발행자가 보내는 `photoId`도 바꿔야 할까요? 답: 이 경우에는 필요 없습니다. 타깃의 입력 템플릿에서만 이름을 바꾸면 감사 큐와 기존 발행 형식은 그대로 유지됩니다.

Floci 2.6.0 구현 문서: [eventbridge](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/eventbridge.md), [sqs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md)
