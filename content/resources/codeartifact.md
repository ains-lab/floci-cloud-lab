---
title: "CodeArtifact"
linkTitle: "구성·변경 · 공식표 125"
description: "팀이 쓰는 소프트웨어 패키지를 공통 저장소에서 배포하고 버전을 고정할 때 씁니다."
role: "configure"
api: "ListRepositories"
keywordsText: "구성·변경 도메인 안에 저장소를 두고 패키지를 읽거나 게시할 주체를 정합니다. ListRepositories에서 repositories의 이름과 도메인을 확인합니다. 패키지 버전은 저장소를 선택한 뒤 별도로 조회합니다. CodeBuild가 의존성을 받을 때 저장소 엔드포인트를 지정합니다. 빌드 기록에는 토큰 대신 저장소와 패키지 버전을 남깁니다. "
weight: 125
url: /resources/codeartifact.html
---

## 최소 구성 {#setup}

도메인 안에 저장소를 두고 패키지를 읽거나 게시할 주체를 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListRepositories`에서 `repositories`의 이름과 도메인을 확인합니다. 패키지 버전은 저장소를 선택한 뒤 별도로 조회합니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws codeartifact list-repositories --query "repositories[].name"
```

## 응용과 연계 {#apply}

CodeBuild가 의존성을 받을 때 저장소 엔드포인트를 지정합니다. 빌드 기록에는 토큰 대신 저장소와 패키지 버전을 남깁니다.

함께 읽기: [CodeBuild]({{< relref "resources/codebuild.md" >}}) · [CodePipeline]({{< relref "resources/codepipeline.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/codeartifact.md) — 공식 지원표 125번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `ListRepositories` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/codeartifact/list-repositories.html)
