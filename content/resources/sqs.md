---
title: "SQS"
linkTitle: "조정 · 공식표 002"
description: "앱과 작업자의 속도가 다를 때 할 일을 대기열에 쌓아 둡니다."
role: "coordinate"
api: "ListQueues · ReceiveMessage"
keywordsText: "조정 표준 큐 하나와 생산자·소비자를 준비합니다. 후속 호출에는 큐 이름이 아니라 큐 URL이 필요합니다. ListQueues로 URL을 찾고 ReceiveMessage에서 Messages[].Body를 읽습니다. 처리가 끝난 뒤에만 받은 영수증 핸들로 삭제합니다. S3 알림 본문의 버킷과 객체 키로 사진을 가져옵니다. 같은 알림이 다시 도착해도 작업 결과를 중복 생성하지 않도록 식별자를 남깁니다. 큐 대기열 메시지"
weight: 2
url: /resources/sqs.html
---

## 최소 구성 {#setup}

표준 큐 하나와 생산자·소비자를 준비합니다. 후속 호출에는 큐 이름이 아니라 큐 URL이 필요합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListQueues`로 URL을 찾고 `ReceiveMessage`에서 `Messages[].Body`를 읽습니다. 처리가 끝난 뒤에만 받은 영수증 핸들로 삭제합니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws sqs list-queues --queue-name-prefix demo
```

## 응용과 연계 {#apply}

S3 알림 본문의 버킷과 객체 키로 사진을 가져옵니다. 같은 알림이 다시 도착해도 작업 결과를 중복 생성하지 않도록 식별자를 남깁니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [SNS]({{< relref "resources/sns.md" >}}) · [Lambda]({{< relref "resources/lambda.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/sqs.md) — 공식 지원표 2번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `ListQueues` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/sqs/list-queues.html)
- [실제 기록 · 실습 1 · S3에 올린 이미지의 알림을 SQS에서 받기]({{< relref "lab-01-s3-sqs.md" >}})
- [실제 기록 · 실습 34 · 작업자가 멈추면 같은 사진을 누가 이어받을까?]({{< relref "lab-34-visibility-lease.md" >}})
