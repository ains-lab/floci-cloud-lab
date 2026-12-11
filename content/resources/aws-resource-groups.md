---
title: "AWS Resource Groups"
linkTitle: "비용·거버넌스 · 공식표 088"
description: "흩어진 자원을 애플리케이션 단위로 묶어 함께 관리할 때 씁니다."
role: "govern"
api: "ListGroupResources"
keywordsText: "비용·거버넌스 그룹 이름과 자원 유형·태그 등 그룹의 포함 기준을 정합니다. 그룹이 자원의 소유권을 바꾸지는 않습니다. ListGroupResources에 그룹 식별자를 주고 결과의 자원 ARN과 유형을 읽습니다. 다음 토큰이 있으면 이어서 조회합니다. 운영 점검 목록을 만들 때 그룹에서 나온 EC2·S3 자원 ARN을 각 서비스 조회로 넘겨 실제 상태를 확인합니다. "
weight: 88
url: /resources/aws-resource-groups.html
---

## 최소 구성 {#setup}

그룹 이름과 자원 유형·태그 등 그룹의 포함 기준을 정합니다. 그룹이 자원의 소유권을 바꾸지는 않습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListGroupResources`에 그룹 식별자를 주고 결과의 자원 ARN과 유형을 읽습니다. 다음 토큰이 있으면 이어서 조회합니다.

## 응용과 연계 {#apply}

운영 점검 목록을 만들 때 그룹에서 나온 EC2·S3 자원 ARN을 각 서비스 조회로 넘겨 실제 상태를 확인합니다.

함께 읽기: [EC2]({{< relref "resources/ec2.md" >}}) · [S3]({{< relref "resources/s3.md" >}}) · [Resource Groups Tagging API]({{< relref "resources/resource-groups-tagging-api.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/resource-groups.md) — 공식 지원표 88번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `ListGroupResources` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/resource-groups/list-group-resources.html)
