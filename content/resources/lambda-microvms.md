---
title: "Lambda MicroVMs"
linkTitle: "실행 · 공식표 010"
description: "미리 준비한 이미지에서 격리된 작은 가상 머신 환경을 시작할 때 씁니다."
role: "run"
api: "ListMicrovmImages"
keywordsText: "실행 MicroVM 이미지와 그 이미지를 쓸 실행 환경을 구분합니다. 이미지 목록을 읽는 데 게스트를 먼저 실행할 필요는 없습니다. ListMicrovmImages로 사용 가능한 이미지 목록을 읽어 사용할 이미지의 식별자를 고릅니다. 목록 조회는 게스트 프로그램 실행 시험이 아닙니다. 배치 작업의 준비 단계에서 승인한 이미지 식별자가 목록에 있는지 대조합니다. 이미지 선택과 실제 작업의 종료 결과를 따로 기록합니다. "
weight: 10
url: /resources/lambda-microvms.html
---

## 최소 구성 {#setup}

MicroVM 이미지와 그 이미지를 쓸 실행 환경을 구분합니다. 이미지 목록을 읽는 데 게스트를 먼저 실행할 필요는 없습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListMicrovmImages`로 사용 가능한 이미지 목록을 읽어 사용할 이미지의 식별자를 고릅니다. 목록 조회는 게스트 프로그램 실행 시험이 아닙니다.

## 응용과 연계 {#apply}

배치 작업의 준비 단계에서 승인한 이미지 식별자가 목록에 있는지 대조합니다. 이미지 선택과 실제 작업의 종료 결과를 따로 기록합니다.

함께 읽기: [Lambda]({{< relref "resources/lambda.md" >}}) · [Lambda Web Functions]({{< relref "resources/lambda-web-functions.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/lambda-microvms.md) — 공식 지원표 10번. 구성 설명과 예시는 실행 기록이 아닙니다.
