---
title: "Resource Groups Tagging API"
linkTitle: "비용·거버넌스 · 공식표 089"
description: "환경이나 비용 담당자 태그를 기준으로 여러 서비스의 자원을 한꺼번에 찾습니다."
role: "govern"
api: "GetResources"
keywordsText: "비용·거버넌스 조회 대상 리전과 team=analytics 같은 태그 키·값, 필요하면 자원 유형 필터를 정합니다. GetResources에 TagFilters를 넣어 ResourceTagMappingList의 ARN과 태그를 읽습니다. 이 조회는 태그 없는 모든 자원의 전수 목록이 아닙니다. 비용 담당자를 찾을 때 태그의 소유 팀과 비용 보고서의 자원 식별자를 대조합니다. 태그가 보인다고 비용 배분이 자동 활성화된 것은 아닙니다. "
weight: 89
url: /resources/resource-groups-tagging-api.html
---

## 최소 구성 {#setup}

조회 대상 리전과 `team=analytics` 같은 태그 키·값, 필요하면 자원 유형 필터를 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetResources`에 `TagFilters`를 넣어 `ResourceTagMappingList`의 ARN과 태그를 읽습니다. 이 조회는 태그 없는 모든 자원의 전수 목록이 아닙니다.

## 응용과 연계 {#apply}

비용 담당자를 찾을 때 태그의 소유 팀과 비용 보고서의 자원 식별자를 대조합니다. 태그가 보인다고 비용 배분이 자동 활성화된 것은 아닙니다.

함께 읽기: [AWS Resource Groups]({{< relref "resources/aws-resource-groups.md" >}}) · [Resource Explorer]({{< relref "resources/resource-explorer.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/resource-groups-tagging.md) — 공식 지원표 89번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetResources` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/resourcegroupstaggingapi/get-resources.html)
