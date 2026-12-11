---
title: "Kinesis Video Streams"
linkTitle: "데이터 · 공식표 025"
description: "카메라별 영상 스트림의 이름과 보관 시간을 관리할 때 씁니다."
role: "data"
api: "DescribeStream"
keywordsText: "데이터 스트림 이름, 미디어 유형, 보관 시간을 정합니다. 보관 시간이 0이면 영상을 보존하지 않는 설정입니다. DescribeStream에 StreamName 또는 StreamARN 중 하나를 넣어 StreamInfo의 상태와 DataRetentionInHours를 읽습니다. 카메라 관리 앱이 장치 ID에 스트림 ARN을 연결해 운영 화면에 표시합니다. 이 버전의 Floci 문서는 스트림 관리만 지원하며 영상 수집·재생은 지원하지 않습니다. "
weight: 25
url: /resources/kinesis-video-streams.html
---

**버전 안내:** 설치된 2.6.0의 지원표에는 없는 항목입니다. 아래 내용은 이후 공식 문서가 설명하는 범위이며 이 설치에서 실행한 로그가 아닙니다.

## 최소 구성 {#setup}

스트림 이름, 미디어 유형, 보관 시간을 정합니다. 보관 시간이 0이면 영상을 보존하지 않는 설정입니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeStream`에 `StreamName` 또는 `StreamARN` 중 하나를 넣어 `StreamInfo`의 상태와 `DataRetentionInHours`를 읽습니다.

## 응용과 연계 {#apply}

카메라 관리 앱이 장치 ID에 스트림 ARN을 연결해 운영 화면에 표시합니다. 이 버전의 Floci 문서는 스트림 관리만 지원하며 영상 수집·재생은 지원하지 않습니다.

함께 읽기: [Kinesis]({{< relref "resources/kinesis.md" >}}) · [S3]({{< relref "resources/s3.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/kinesisvideo.md) — 공식 지원표 25번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeStream` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/kinesisvideo/describe-stream.html)
