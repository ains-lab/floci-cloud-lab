---
title: "ECS"
linkTitle: "실행 · 공식표 081"
description: "컨테이너에 어떤 이미지와 자원을 줄지 선언하고 서비스나 일회성 작업으로 실행합니다."
role: "run"
api: "DescribeTaskDefinition"
keywordsText: "실행 작업 정의에 컨테이너 이름·이미지·CPU·메모리를 넣습니다. 실제 실행에는 클러스터와 실행 방식도 필요합니다. DescribeTaskDefinition에 작업 정의의 패밀리와 리비전을 넣고 taskDefinition.containerDefinitions에서 이미지를 확인합니다. 배포 도구가 ECR 이미지 버전과 작업 정의 리비전을 함께 넘깁니다. 서비스가 어느 리비전의 작업을 실제 실행 중인지 따로 확인합니다. "
weight: 81
url: /resources/ecs.html
---

## 최소 구성 {#setup}

작업 정의에 컨테이너 이름·이미지·CPU·메모리를 넣습니다. 실제 실행에는 클러스터와 실행 방식도 필요합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeTaskDefinition`에 작업 정의의 패밀리와 리비전을 넣고 `taskDefinition.containerDefinitions`에서 이미지를 확인합니다.

## 응용과 연계 {#apply}

배포 도구가 ECR 이미지 버전과 작업 정의 리비전을 함께 넘깁니다. 서비스가 어느 리비전의 작업을 실제 실행 중인지 따로 확인합니다.

함께 읽기: [ECR]({{< relref "resources/ecr.md" >}}) · [Amazon MQ]({{< relref "resources/amazon-mq.md" >}}) · [SQS]({{< relref "resources/sqs.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/ecs.md) — 공식 지원표 81번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeTaskDefinition` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/ecs/describe-task-definition.html)
