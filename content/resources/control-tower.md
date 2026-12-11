---
title: "Control Tower"
linkTitle: "비용·거버넌스 · 공식표 120"
description: "여러 AWS 계정의 초기 운영 기준을 한곳에서 관리할 때 씁니다."
role: "govern"
api: "GetLandingZone"
keywordsText: "비용·거버넌스 관리 계정, 조직 구조, 랜딩 존을 준비합니다. 랜딩 존은 계정 운영 기준을 담은 구성입니다. GetLandingZone에 랜딩 존 식별자를 넣어 landingZone의 버전과 상태를 읽습니다. Organizations의 조직 단위와 랜딩 존 설정을 대조해 새 계정을 어느 곳에 둘지 결정합니다. 상태 조회만으로 모든 계정의 준수를 보장하지 않습니다. "
weight: 120
url: /resources/control-tower.html
---

## 최소 구성 {#setup}

관리 계정, 조직 구조, 랜딩 존을 준비합니다. 랜딩 존은 계정 운영 기준을 담은 구성입니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetLandingZone`에 랜딩 존 식별자를 넣어 `landingZone`의 버전과 상태를 읽습니다.

## 응용과 연계 {#apply}

Organizations의 조직 단위와 랜딩 존 설정을 대조해 새 계정을 어느 곳에 둘지 결정합니다. 상태 조회만으로 모든 계정의 준수를 보장하지 않습니다.

함께 읽기: [Organizations]({{< relref "resources/organizations.md" >}}) · [Control Catalog]({{< relref "resources/control-catalog.md" >}}) · [AWS Config]({{< relref "resources/aws-config.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/controltower.md) — 공식 지원표 120번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetLandingZone` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/controltower/get-landing-zone.html)
