---
title: "Resource Explorer"
linkTitle: "비용·거버넌스 · 공식표 090"
description: "이름이나 유형만 알고 있을 때 여러 서비스의 자원 식별자를 검색합니다."
role: "govern"
api: "Search"
keywordsText: "비용·거버넌스 자원을 색인할 리전과 검색 뷰를 준비합니다. 여러 리전을 검색하려면 집계 범위를 확인합니다. Search에 service:ec2 같은 질의와 사용할 뷰를 주고 Resources에서 ARN과 리전을 읽습니다. 찾은 ARN을 서비스별 조회에 넘겨 실제 상태를 봅니다. 색인 갱신 지연 때문에 검색에 없다는 사실만으로 삭제를 확정하지 않습니다. "
weight: 90
url: /resources/resource-explorer.html
---

## 최소 구성 {#setup}

자원을 색인할 리전과 검색 뷰를 준비합니다. 여러 리전을 검색하려면 집계 범위를 확인합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`Search`에 `service:ec2` 같은 질의와 사용할 뷰를 주고 `Resources`에서 ARN과 리전을 읽습니다.

## 응용과 연계 {#apply}

찾은 ARN을 서비스별 조회에 넘겨 실제 상태를 봅니다. 색인 갱신 지연 때문에 검색에 없다는 사실만으로 삭제를 확정하지 않습니다.

함께 읽기: [AWS Resource Groups]({{< relref "resources/aws-resource-groups.md" >}}) · [Resource Groups Tagging API]({{< relref "resources/resource-groups-tagging-api.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/resource-explorer.md) — 공식 지원표 90번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `Search` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/resource-explorer-2/search.html)
