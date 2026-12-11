---
title: "AWS Batch"
linkTitle: "실행 · 공식표 109"
description: "서로 독립적인 계산 작업이 자원을 기다렸다가 순서대로 실행되도록 할 때 씁니다."
role: "run"
api: "DescribeJobQueues"
keywordsText: "실행 작업 정의, 작업 큐, 연결할 컴퓨팅 환경과 우선순위를 정합니다. DescribeJobQueues에 큐 이름을 주고 jobQueues에서 큐 상태와 computeEnvironmentOrder를 확인합니다. 큐 활성 상태가 작업 완료를 의미하지는 않습니다. S3 입력 키를 배치 작업의 인수로 넘기고 결과 키와 작업 ID를 함께 남깁니다. 실패한 항목만 골라 다시 제출하기 쉽습니다. "
weight: 109
url: /resources/aws-batch.html
---

## 최소 구성 {#setup}

작업 정의, 작업 큐, 연결할 컴퓨팅 환경과 우선순위를 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeJobQueues`에 큐 이름을 주고 `jobQueues`에서 큐 상태와 `computeEnvironmentOrder`를 확인합니다. 큐 활성 상태가 작업 완료를 의미하지는 않습니다.

## 응용과 연계 {#apply}

S3 입력 키를 배치 작업의 인수로 넘기고 결과 키와 작업 ID를 함께 남깁니다. 실패한 항목만 골라 다시 제출하기 쉽습니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [CodeBuild]({{< relref "resources/codebuild.md" >}}) · [ECR]({{< relref "resources/ecr.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/batch.md) — 공식 지원표 109번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeJobQueues` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/batch/describe-job-queues.html)
