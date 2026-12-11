---
title: "Amazon Detective"
linkTitle: "신원·권한 · 공식표 054"
description: "여러 계정의 활동을 한데 모아 보안 사건을 조사하려 할 때 어느 조사용 그래프를 사용할지 찾습니다."
role: "protect"
api: "ListGraphs"
keywordsText: "신원·권한 조직의 관리 계정에서 실습 계정을 Detective 관리자로 지정해 해당 리전에 조직용 행동 그래프 하나를 마련합니다. ListGraphs를 지정한 관리자 계정의 해당 리전에서 빈 요청으로 호출합니다. GraphList의 Arn은 이 계정에서 볼 수 있는 그래프의 식별자입니다. 빈 목록은 이 범위에서 볼 그래프가 없다는 뜻입니다. 보안 운영 앱에서 선택한 그래프 ARN을 ListMembers의 GraphArn으로 넘기고 조사 대상 계정 ID가 회원 목록에 있는지 봅니다. 그래프나 회원이 등록된 것만으로 실제 활동 기록이 수집됐다고 볼 수는 없습니다. "
weight: 54
url: /resources/amazon-detective.html
---

## 최소 구성 {#setup}

조직의 관리 계정에서 실습 계정을 Detective 관리자로 지정해 해당 리전에 조직용 행동 그래프 하나를 마련합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListGraphs`를 지정한 관리자 계정의 해당 리전에서 빈 요청으로 호출합니다. GraphList의 Arn은 이 계정에서 볼 수 있는 그래프의 식별자입니다. 빈 목록은 이 범위에서 볼 그래프가 없다는 뜻입니다.

## 응용과 연계 {#apply}

보안 운영 앱에서 선택한 그래프 ARN을 `ListMembers`의 GraphArn으로 넘기고 조사 대상 계정 ID가 회원 목록에 있는지 봅니다. 그래프나 회원이 등록된 것만으로 실제 활동 기록이 수집됐다고 볼 수는 없습니다.

함께 읽기: [GuardDuty]({{< relref "resources/guardduty.md" >}}) · [Security Hub]({{< relref "resources/security-hub.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/detective.md) — 공식 지원표 54번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `ListGraphs` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/detective/list-graphs.html)
