---
title: "CodeGuru Reviewer"
linkTitle: "구성·변경 · 공식표 124"
description: "코드 검토 대상으로 어느 저장소를 연결했는지 파악할 때 씁니다."
role: "configure"
api: "DescribeRepositoryAssociation"
keywordsText: "구성·변경 연결할 저장소와 저장소 연결 ARN을 준비합니다. 연결 자체는 코드 검토 결과가 아닙니다. DescribeRepositoryAssociation에 ARN을 넣고 RepositoryAssociation에서 이름과 State를 확인합니다. 릴리스 점검에서 연결된 저장소 이름과 변경을 올린 저장소를 맞춥니다. 실제 검토 권고는 코드 검토 ID로 따로 찾습니다. "
weight: 124
url: /resources/codeguru-reviewer.html
---

## 최소 구성 {#setup}

연결할 저장소와 저장소 연결 ARN을 준비합니다. 연결 자체는 코드 검토 결과가 아닙니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeRepositoryAssociation`에 ARN을 넣고 `RepositoryAssociation`에서 이름과 `State`를 확인합니다.

## 응용과 연계 {#apply}

릴리스 점검에서 연결된 저장소 이름과 변경을 올린 저장소를 맞춥니다. 실제 검토 권고는 코드 검토 ID로 따로 찾습니다.

함께 읽기: [CodeBuild]({{< relref "resources/codebuild.md" >}}) · [CodePipeline]({{< relref "resources/codepipeline.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/codegurureviewer.md) — 공식 지원표 124번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeRepositoryAssociation` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/codeguru-reviewer/describe-repository-association.html)
