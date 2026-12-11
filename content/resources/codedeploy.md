---
title: "CodeDeploy"
linkTitle: "구성·변경 · 공식표 110"
description: "준비한 코드 버전을 여러 대상에 일정한 절차로 배포하고 결과를 추적합니다."
role: "configure"
api: "GetApplication"
keywordsText: "구성·변경 애플리케이션, 배포 그룹, 애플리케이션 리비전을 준비합니다. 대상에 따라 배포 설정과 역할도 정합니다. GetApplication에 이름을 넣어 application의 컴퓨팅 플랫폼을 읽습니다. 어느 리비전이 배포됐는지는 배포 ID의 이력을 봅니다. CodePipeline이 빌드 산출물을 넘길 때 대상 그룹과 리비전을 함께 기록합니다. 실패 시 이전 정상 리비전을 식별할 수 있습니다. "
weight: 110
url: /resources/codedeploy.html
---

## 최소 구성 {#setup}

애플리케이션, 배포 그룹, 애플리케이션 리비전을 준비합니다. 대상에 따라 배포 설정과 역할도 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetApplication`에 이름을 넣어 `application`의 컴퓨팅 플랫폼을 읽습니다. 어느 리비전이 배포됐는지는 배포 ID의 이력을 봅니다.

## 응용과 연계 {#apply}

CodePipeline이 빌드 산출물을 넘길 때 대상 그룹과 리비전을 함께 기록합니다. 실패 시 이전 정상 리비전을 식별할 수 있습니다.

함께 읽기: [CodePipeline]({{< relref "resources/codepipeline.md" >}}) · [CodeBuild]({{< relref "resources/codebuild.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/codedeploy.md) — 공식 지원표 110번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetApplication` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/deploy/get-application.html)
