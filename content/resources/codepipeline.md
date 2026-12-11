---
title: "CodePipeline"
linkTitle: "구성·변경 · 공식표 111"
description: "소스 변경부터 빌드·승인·배포까지 단계별 실행 순서를 관리합니다."
role: "configure"
api: "StartPipelineExecution"
keywordsText: "구성·변경 파이프라인 이름, 소스·빌드·배포 단계와 단계 사이에 넘길 산출물을 정합니다. 시험에는 격리한 대상만 사용합니다. StartPipelineExecution에 시험 파이프라인 이름을 넣고 받은 pipelineExecutionId로 GetPipelineExecution의 상태를 조회합니다. 시작 응답은 배포 완료가 아닙니다. CodeBuild의 산출물을 CodeDeploy에 넘깁니다. 실패 시 파이프라인 실행 ID에서 실패한 단계와 그 단계의 작업 ID를 따라갑니다. "
weight: 111
url: /resources/codepipeline.html
---

## 최소 구성 {#setup}

파이프라인 이름, 소스·빌드·배포 단계와 단계 사이에 넘길 산출물을 정합니다. 시험에는 격리한 대상만 사용합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`StartPipelineExecution`에 시험 파이프라인 이름을 넣고 받은 `pipelineExecutionId`로 `GetPipelineExecution`의 상태를 조회합니다. 시작 응답은 배포 완료가 아닙니다.

## 응용과 연계 {#apply}

CodeBuild의 산출물을 CodeDeploy에 넘깁니다. 실패 시 파이프라인 실행 ID에서 실패한 단계와 그 단계의 작업 ID를 따라갑니다.

함께 읽기: [CodeDeploy]({{< relref "resources/codedeploy.md" >}}) · [CodeBuild]({{< relref "resources/codebuild.md" >}}) · [CodeGuru Reviewer]({{< relref "resources/codeguru-reviewer.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/codepipeline.md) — 공식 지원표 111번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `StartPipelineExecution` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/codepipeline/start-pipeline-execution.html)
