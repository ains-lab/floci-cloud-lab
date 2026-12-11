---
title: "Amazon SageMaker"
linkTitle: "실행 · 공식표 130"
description: "학습한 모델을 어떤 이미지와 파일로 배포할지 기록할 때 씁니다."
role: "run"
api: "DescribeModel"
keywordsText: "실행 모델 이름, 추론 컨테이너 이미지, 실행 역할을 정합니다. 모델 파일이 별도라면 그 위치도 지정합니다. DescribeModel에 모델 이름을 주고 PrimaryContainer 또는 Containers에서 이미지와 모델 데이터 위치를 읽습니다. ECR 이미지와 S3 모델 파일의 조합을 고정한 뒤 엔드포인트 구성에서 모델을 선택합니다. 모델 등록과 추론 성공은 별개입니다. "
weight: 130
url: /resources/amazon-sagemaker.html
---

## 최소 구성 {#setup}

모델 이름, 추론 컨테이너 이미지, 실행 역할을 정합니다. 모델 파일이 별도라면 그 위치도 지정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeModel`에 모델 이름을 주고 `PrimaryContainer` 또는 `Containers`에서 이미지와 모델 데이터 위치를 읽습니다.

## 응용과 연계 {#apply}

ECR 이미지와 S3 모델 파일의 조합을 고정한 뒤 엔드포인트 구성에서 모델을 선택합니다. 모델 등록과 추론 성공은 별개입니다.

함께 읽기: [ECR]({{< relref "resources/ecr.md" >}}) · [S3]({{< relref "resources/s3.md" >}}) · [SageMaker Runtime]({{< relref "resources/sagemaker-runtime.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/sagemaker.md) — 공식 지원표 130번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeModel` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/sagemaker/describe-model.html)
