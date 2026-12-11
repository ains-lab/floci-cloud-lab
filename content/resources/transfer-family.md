---
title: "Transfer Family"
linkTitle: "데이터 · 공식표 145"
description: "파트너가 기존 파일 전송 프로그램으로 S3 등에 파일을 올리도록 창구를 제공할 때 씁니다."
role: "data"
api: "DescribeServer"
keywordsText: "데이터 서버의 프로토콜, 사용자 인증 방식, 홈 디렉터리와 저장소 역할을 정합니다. DescribeServer에 서버 ID를 넣어 Server의 프로토콜과 상태를 읽습니다. 설정 조회는 실제 SFTP 전송 시험이 아닙니다. 파트너별 S3 접두사를 지정하고 업로드된 객체 키를 후속 처리 큐에 전달합니다. 파트너 간 디렉터리가 분리되는지도 별도로 검증합니다. "
weight: 145
url: /resources/transfer-family.html
---

## 최소 구성 {#setup}

서버의 프로토콜, 사용자 인증 방식, 홈 디렉터리와 저장소 역할을 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeServer`에 서버 ID를 넣어 `Server`의 프로토콜과 상태를 읽습니다. 설정 조회는 실제 SFTP 전송 시험이 아닙니다.

## 응용과 연계 {#apply}

파트너별 S3 접두사를 지정하고 업로드된 객체 키를 후속 처리 큐에 전달합니다. 파트너 간 디렉터리가 분리되는지도 별도로 검증합니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [DataSync]({{< relref "resources/datasync.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/transfer.md) — 공식 지원표 145번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeServer` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/transfer/describe-server.html)
