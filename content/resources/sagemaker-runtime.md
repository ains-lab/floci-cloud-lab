---
title: "SageMaker Runtime"
linkTitle: "실행 · 공식표 131"
description: "이미 배포한 모델에 입력을 보내 예측 결과를 받을 때 쓰는 호출 창구입니다."
role: "run"
api: "POST /endpoints/{EndpointName}/invocations"
keywordsText: "실행 실행 가능한 모델 컨테이너, 준비된 엔드포인트, 모델이 받는 입력 형식이 필요합니다. InvokeEndpoint로 엔드포인트 이름, 콘텐츠 유형과 요청 본문을 전달합니다. 결과 본문을 모델이 약속한 형식으로 읽습니다. 로컬 추론에는 실행 백엔드가 필요합니다. 앱이 입력을 JSON으로 보내면 SageMaker Runtime이 응답을 돌려줍니다. 앱은 엔드포인트 이름뿐 아니라 출력 구조도 예상과 맞는지 확인합니다. "
weight: 131
url: /resources/sagemaker-runtime.html
---

## 최소 구성 {#setup}

실행 가능한 모델 컨테이너, 준비된 엔드포인트, 모델이 받는 입력 형식이 필요합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`InvokeEndpoint`로 엔드포인트 이름, 콘텐츠 유형과 요청 본문을 전달합니다. 결과 본문을 모델이 약속한 형식으로 읽습니다. 로컬 추론에는 실행 백엔드가 필요합니다.

## 응용과 연계 {#apply}

앱이 입력을 JSON으로 보내면 SageMaker Runtime이 응답을 돌려줍니다. 앱은 엔드포인트 이름뿐 아니라 출력 구조도 예상과 맞는지 확인합니다.

함께 읽기: [Amazon SageMaker]({{< relref "resources/amazon-sagemaker.md" >}}) · [ECR]({{< relref "resources/ecr.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/sagemaker.md?plain=1#L98) — 공식 지원표 131번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `InvokeEndpoint` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/sagemaker-runtime/invoke-endpoint.html)
