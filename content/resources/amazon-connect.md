---
title: "Amazon Connect"
linkTitle: "연결 · 공식표 055"
description: "고객 상담 기록을 저장할 곳을 정하기 전에 어떤 연락 센터를 설정하고 있는지 확인합니다."
role: "connect"
api: "DescribeInstance"
keywordsText: "연결 사용자 관리 방식을 CONNECT_MANAGED로, 별칭을 helpdesk-demo로 정해 연락 센터 하나를 만듭니다. 수신·발신 통화 허용 여부를 지정하고 생성 응답의 Id를 보관합니다. DescribeInstance의 InstanceId에 helpdesk-demo를 만들 때 받은 Id를 넣습니다. Instance의 InstanceAlias와 InstanceStatus를 봅니다. Floci에서는 처음부터 ACTIVE여도 실제 전화를 받을 수 있다는 뜻은 아닙니다. 채팅 기록을 S3에 보관할 때 같은 인스턴스 ID에 CHAT_TRANSCRIPTS, 대상 버킷 이름, 접두사 chat/를 연결합니다. 실습에서는 저장 설정을 다시 읽어 비교하고 실제 상담 기록이 생겼다고 가정하지 않습니다. "
weight: 55
url: /resources/amazon-connect.html
---

## 최소 구성 {#setup}

사용자 관리 방식을 CONNECT_MANAGED로, 별칭을 helpdesk-demo로 정해 연락 센터 하나를 만듭니다. 수신·발신 통화 허용 여부를 지정하고 생성 응답의 Id를 보관합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeInstance`의 InstanceId에 helpdesk-demo를 만들 때 받은 Id를 넣습니다. Instance의 InstanceAlias와 InstanceStatus를 봅니다. Floci에서는 처음부터 ACTIVE여도 실제 전화를 받을 수 있다는 뜻은 아닙니다.

## 응용과 연계 {#apply}

채팅 기록을 S3에 보관할 때 같은 인스턴스 ID에 CHAT_TRANSCRIPTS, 대상 버킷 이름, 접두사 chat/를 연결합니다. 실습에서는 저장 설정을 다시 읽어 비교하고 실제 상담 기록이 생겼다고 가정하지 않습니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [Amazon AppIntegrations]({{< relref "resources/amazon-appintegrations.md" >}}) · [Step Functions]({{< relref "resources/step-functions.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/connect.md) — 공식 지원표 55번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeInstance` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/connect/describe-instance.html)
