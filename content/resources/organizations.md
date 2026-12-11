---
title: "Organizations"
linkTitle: "비용·거버넌스 · 공식표 017"
description: "여러 AWS 계정을 조직 단위로 묶어 공통 정책을 적용할 때 씁니다."
role: "govern"
api: "ListRoots"
keywordsText: "비용·거버넌스 조직 관리 계정, 조직의 루트, 필요하면 하위 조직 단위를 준비합니다. 루트는 계정의 루트 사용자가 아닙니다. ListRoots 결과의 Roots[].Id로 최상위를 식별합니다. 그 아래에 속한 계정·조직 단위는 별도로 조회합니다. 개발·운영 계정을 다른 조직 단위에 두면 Control Tower가 적용할 기준을 구분할 수 있습니다. 계정 이동 시 목적지의 정책도 검토합니다. "
weight: 17
url: /resources/organizations.html
---

## 최소 구성 {#setup}

조직 관리 계정, 조직의 루트, 필요하면 하위 조직 단위를 준비합니다. 루트는 계정의 루트 사용자가 아닙니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListRoots` 결과의 `Roots[].Id`로 최상위를 식별합니다. 그 아래에 속한 계정·조직 단위는 별도로 조회합니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws organizations list-roots --query "Roots[].Name"
```

## 응용과 연계 {#apply}

개발·운영 계정을 다른 조직 단위에 두면 Control Tower가 적용할 기준을 구분할 수 있습니다. 계정 이동 시 목적지의 정책도 검토합니다.

함께 읽기: [Control Tower]({{< relref "resources/control-tower.md" >}}) · [Control Catalog]({{< relref "resources/control-catalog.md" >}}) · [AWS Account Management]({{< relref "resources/aws-account-management.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/organizations.md) — 공식 지원표 17번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `ListRoots` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/organizations/list-roots.html)
