---
title: "SNS"
linkTitle: "조정 · 공식표 003"
description: "같은 소식을 여러 구독자에게 각각 전달할 때 씁니다."
role: "coordinate"
api: "ListSubscriptionsByTopic"
keywordsText: "조정 토픽을 만들고 구독 프로토콜과 수신 대상을 연결합니다. 큐가 받을 때는 해당 토픽의 쓰기를 허용해야 합니다. ListSubscriptionsByTopic에 토픽 ARN을 넣고 Subscriptions의 Protocol과 Endpoint를 읽습니다. 구독 목록이 메시지 도착 증거는 아닙니다. 상품 변경 소식을 한 번 발행하고 검색 색인용·감사용 SQS 큐에서 각각 소비합니다. 메시지 속성에 필터를 걸어 필요한 종류만 받을 수도 있습니다. "
weight: 3
url: /resources/sns.html
---

## 최소 구성 {#setup}

토픽을 만들고 구독 프로토콜과 수신 대상을 연결합니다. 큐가 받을 때는 해당 토픽의 쓰기를 허용해야 합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListSubscriptionsByTopic`에 토픽 ARN을 넣고 `Subscriptions`의 `Protocol`과 `Endpoint`를 읽습니다. 구독 목록이 메시지 도착 증거는 아닙니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws sns list-topics --query "Topics[].TopicArn"
```

## 응용과 연계 {#apply}

상품 변경 소식을 한 번 발행하고 검색 색인용·감사용 SQS 큐에서 각각 소비합니다. 메시지 속성에 필터를 걸어 필요한 종류만 받을 수도 있습니다.

함께 읽기: [SQS]({{< relref "resources/sqs.md" >}}) · [S3]({{< relref "resources/s3.md" >}}) · [Lambda]({{< relref "resources/lambda.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/sns.md) — 공식 지원표 3번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `ListSubscriptionsByTopic` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/sns/list-subscriptions-by-topic.html)
- [실제 기록 · 실습 5 · 한 작업을 보낼 때와 두 구독자에게 알릴 때]({{< relref "lab-05-sns-sqs.md" >}})
- [실제 기록 · 실습 35 · 본문은 같은데 검토 큐에는 왜 한 건만 올까?]({{< relref "lab-35-subscription-filter.md" >}})
