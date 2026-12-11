---
title: "Control Catalog"
linkTitle: "비용·거버넌스 · 공식표 118"
description: "조직이 지켜야 할 점검 항목을 찾아 어떤 통제를 적용할지 고를 때 씁니다."
role: "govern"
api: "ListControls"
keywordsText: "비용·거버넌스 검토할 통제 목적이나 영역을 정합니다. 목록을 읽는 일과 특정 계정에 통제를 켜는 일은 별개입니다. ListControls의 Controls에서 이름과 ARN을 읽고 다음 페이지 토큰이 있으면 이어서 조회합니다. Control Tower에서 쓸 통제를 고를 때 목록의 ARN과 실제 활성화된 통제를 대조합니다. 목록에 있다는 이유만으로 적용됐다고 판단하지 않습니다. "
weight: 118
url: /resources/control-catalog.html
---

## 최소 구성 {#setup}

검토할 통제 목적이나 영역을 정합니다. 목록을 읽는 일과 특정 계정에 통제를 켜는 일은 별개입니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListControls`의 `Controls`에서 이름과 ARN을 읽고 다음 페이지 토큰이 있으면 이어서 조회합니다.

## 응용과 연계 {#apply}

Control Tower에서 쓸 통제를 고를 때 목록의 ARN과 실제 활성화된 통제를 대조합니다. 목록에 있다는 이유만으로 적용됐다고 판단하지 않습니다.

함께 읽기: [Control Tower]({{< relref "resources/control-tower.md" >}}) · [Organizations]({{< relref "resources/organizations.md" >}}) · [AWS Config]({{< relref "resources/aws-config.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/controlcatalog.md) — 공식 지원표 118번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `ListControls` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/controlcatalog/list-controls.html)
