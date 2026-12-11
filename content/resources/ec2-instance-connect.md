---
title: "EC2 Instance Connect"
linkTitle: "연결 · 공식표 084"
description: "관리 중인 인스턴스에 장기 키를 미리 배포하지 않고 짧은 시간 쓸 SSH 공개 키를 전달합니다."
role: "connect"
api: "SendSSHPublicKey"
keywordsText: "연결 소유한 시험 인스턴스, 지원되는 게스트 구성, OS 사용자와 일치하는 공개 키가 필요합니다. 개인 키는 서버나 API에 보내지 않습니다. SendSSHPublicKey에 인스턴스 ID와 OS 사용자, 임시 공개 키를 보냅니다. Success는 키 전달 결과이지 SSH 연결 성공이 아닙니다. EC2 관리 절차에서는 키 전달 후 별도로 승인된 네트워크 경로와 게스트의 SSH 서비스를 점검합니다. 로컬에서 게스트가 없으면 접속을 검증할 수 없습니다. "
weight: 84
url: /resources/ec2-instance-connect.html
---

## 최소 구성 {#setup}

소유한 시험 인스턴스, 지원되는 게스트 구성, OS 사용자와 일치하는 공개 키가 필요합니다. 개인 키는 서버나 API에 보내지 않습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`SendSSHPublicKey`에 인스턴스 ID와 OS 사용자, 임시 공개 키를 보냅니다. `Success`는 키 전달 결과이지 SSH 연결 성공이 아닙니다.

## 응용과 연계 {#apply}

EC2 관리 절차에서는 키 전달 후 별도로 승인된 네트워크 경로와 게스트의 SSH 서비스를 점검합니다. 로컬에서 게스트가 없으면 접속을 검증할 수 없습니다.

함께 읽기: [EC2]({{< relref "resources/ec2.md" >}}) · [IAM]({{< relref "resources/iam.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/ec2-instance-connect.md) — 공식 지원표 84번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `SendSSHPublicKey` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/ec2-instance-connect/send-ssh-public-key.html)
