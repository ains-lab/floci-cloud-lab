---
title: "Amazon MQ"
linkTitle: "조정 · 공식표 065"
description: "메일 발송처럼 나중에 처리할 일을 큐에 넣을 때 메시지를 주고받을 RabbitMQ 서버의 상태와 주소를 확인합니다."
role: "coordinate"
api: "DescribeBroker"
keywordsText: "조정 실습 리전에 초기 사용자 한 명을 갖는 RabbitMQ 브로커 mail-jobs를 준비합니다. Floci가 지원하는 배포 방식은 SINGLE_INSTANCE이며, 조회에 사용할 BrokerId는 생성 응답에서 가져옵니다. DescribeBroker에 mail-jobs의 BrokerId를 넣습니다. BrokerState와 BrokerInstances의 Endpoints를 읽습니다. RUNNING은 브로커 상태이고 메시지 앱이 연결할 곳은 관리 콘솔 URL이 아닌 AMQP 주소입니다. 메일 발행 앱과 발송 작업자를 같은 AMQP 주소와 큐에 연결합니다. 발행한 작업 번호를 작업자가 받았는지 비교하려면 실제 RabbitMQ 컨테이너가 필요합니다. 모의 모드에서는 브로커 설정만 조회할 수 있습니다. "
weight: 65
url: /resources/amazon-mq.html
---

## 최소 구성 {#setup}

실습 리전에 초기 사용자 한 명을 갖는 RabbitMQ 브로커 mail-jobs를 준비합니다. Floci가 지원하는 배포 방식은 SINGLE_INSTANCE이며, 조회에 사용할 BrokerId는 생성 응답에서 가져옵니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeBroker`에 mail-jobs의 BrokerId를 넣습니다. BrokerState와 BrokerInstances의 Endpoints를 읽습니다. RUNNING은 브로커 상태이고 메시지 앱이 연결할 곳은 관리 콘솔 URL이 아닌 AMQP 주소입니다.

## 응용과 연계 {#apply}

메일 발행 앱과 발송 작업자를 같은 AMQP 주소와 큐에 연결합니다. 발행한 작업 번호를 작업자가 받았는지 비교하려면 실제 RabbitMQ 컨테이너가 필요합니다. 모의 모드에서는 브로커 설정만 조회할 수 있습니다.

함께 읽기: [SQS]({{< relref "resources/sqs.md" >}}) · [ECS]({{< relref "resources/ecs.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/amazonmq.md) — 공식 지원표 65번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeBroker` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/mq/describe-broker.html)
