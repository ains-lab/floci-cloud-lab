---
title: "DataSync"
linkTitle: "데이터 · 공식표 146"
description: "파일을 반복해서 복사할 때 원본과 목적지, 제외 규칙을 재사용합니다."
role: "data"
api: "DescribeTask"
keywordsText: "데이터 원본 위치와 목적지 위치를 만들고 두 위치를 연결하는 작업을 정의합니다. 위치 유형에 따라 에이전트가 필요합니다. DescribeTask에 작업 ARN을 넣고 SourceLocationArn, DestinationLocationArn, 필터를 확인합니다. 작업 실행 결과와 혼동하지 않습니다. 파일 서버에서 S3로 옮길 때 작업 설정에서 목적지를 확인하고 실행 후에는 양쪽 파일 수와 검증 결과를 대조합니다. "
weight: 146
url: /resources/datasync.html
---

## 최소 구성 {#setup}

원본 위치와 목적지 위치를 만들고 두 위치를 연결하는 작업을 정의합니다. 위치 유형에 따라 에이전트가 필요합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeTask`에 작업 ARN을 넣고 `SourceLocationArn`, `DestinationLocationArn`, 필터를 확인합니다. 작업 실행 결과와 혼동하지 않습니다.

## 응용과 연계 {#apply}

파일 서버에서 S3로 옮길 때 작업 설정에서 목적지를 확인하고 실행 후에는 양쪽 파일 수와 검증 결과를 대조합니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [Transfer Family]({{< relref "resources/transfer-family.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/datasync.md) — 공식 지원표 146번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeTask` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/datasync/describe-task.html)
