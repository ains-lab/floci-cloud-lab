---
title: "ECR"
linkTitle: "구성·변경 · 공식표 087"
description: "배포할 컨테이너 이미지를 보관하고 각 환경이 같은 이미지를 받게 할 때 씁니다."
role: "configure"
api: "DescribeRepositories"
keywordsText: "구성·변경 리포지토리 이름, 이미지를 올릴 주체와 받을 주체의 권한을 정합니다. 태그와 콘텐츠 다이제스트를 구분합니다. DescribeRepositories에 저장소 이름을 넣어 repositories[].repositoryUri를 확인합니다. 내부 이미지와 다이제스트는 DescribeImages에서 조회합니다. ECS 작업 정의에 이미지 URI와 다이제스트를 지정하면 같은 태그가 다른 이미지로 옮겨져도 배포 버전을 식별할 수 있습니다. "
weight: 87
url: /resources/ecr.html
---

## 최소 구성 {#setup}

리포지토리 이름, 이미지를 올릴 주체와 받을 주체의 권한을 정합니다. 태그와 콘텐츠 다이제스트를 구분합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeRepositories`에 저장소 이름을 넣어 `repositories[].repositoryUri`를 확인합니다. 내부 이미지와 다이제스트는 `DescribeImages`에서 조회합니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws ecr describe-repositories --query "repositories[].repositoryName"
```

## 응용과 연계 {#apply}

ECS 작업 정의에 이미지 URI와 다이제스트를 지정하면 같은 태그가 다른 이미지로 옮겨져도 배포 버전을 식별할 수 있습니다.

함께 읽기: [ECS]({{< relref "resources/ecs.md" >}}) · [Amazon Inspector]({{< relref "resources/amazon-inspector.md" >}}) · [Security Hub]({{< relref "resources/security-hub.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/ecr.md) — 공식 지원표 87번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeRepositories` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/ecr/describe-repositories.html)
