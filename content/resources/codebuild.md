---
title: "CodeBuild"
linkTitle: "구성·변경 · 공식표 108"
description: "소스 코드를 정해진 환경에서 빌드하거나 테스트할 때 씁니다."
role: "configure"
api: "BatchGetProjects"
keywordsText: "구성·변경 빌드 프로젝트에 소스, 빌드 이미지, 실행 역할, 빌드 명세를 지정합니다. BatchGetProjects에 프로젝트 이름 목록을 전달해 projects의 소스·환경과 projectsNotFound를 구분합니다. 빌드 결과는 실행 ID로 따로 봅니다. CodePipeline이 소스 리비전을 빌드에 넘기고 성공한 결과물만 배포로 보냅니다. 프로젝트 설정과 실제 빌드 리비전을 함께 비교합니다. "
weight: 108
url: /resources/codebuild.html
---

## 최소 구성 {#setup}

빌드 프로젝트에 소스, 빌드 이미지, 실행 역할, 빌드 명세를 지정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`BatchGetProjects`에 프로젝트 이름 목록을 전달해 `projects`의 소스·환경과 `projectsNotFound`를 구분합니다. 빌드 결과는 실행 ID로 따로 봅니다.

## 응용과 연계 {#apply}

CodePipeline이 소스 리비전을 빌드에 넘기고 성공한 결과물만 배포로 보냅니다. 프로젝트 설정과 실제 빌드 리비전을 함께 비교합니다.

함께 읽기: [CodePipeline]({{< relref "resources/codepipeline.md" >}}) · [AWS Batch]({{< relref "resources/aws-batch.md" >}}) · [ECR]({{< relref "resources/ecr.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/codebuild.md) — 공식 지원표 108번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `BatchGetProjects` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/codebuild/batch-get-projects.html)
