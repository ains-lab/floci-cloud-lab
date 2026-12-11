---
title: "Lambda Web Functions"
linkTitle: "실행 · 공식표 011"
description: "HTTP 요청을 받는 함수를 여러 코드 버전으로 배포하고 트래픽을 나눌 때 씁니다."
role: "run"
api: "ListWebFunctionRevisions"
keywordsText: "실행 웹 함수, 코드와 설정을 묶은 리비전, 요청을 받을 엔드포인트를 준비합니다. ListWebFunctionRevisions에 웹 함수 식별자를 넣고 최신 리비전과 상태를 확인합니다. 등록된 리비전이 곧 현재 서비스되는 리비전인 것은 아닙니다. 배포 도구는 새 리비전 상태를 확인한 뒤 엔드포인트의 가중치를 조정합니다. 준비에 실패한 리비전은 트래픽 대상에서 제외합니다. "
weight: 11
url: /resources/lambda-web-functions.html
---

## 최소 구성 {#setup}

웹 함수, 코드와 설정을 묶은 리비전, 요청을 받을 엔드포인트를 준비합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListWebFunctionRevisions`에 웹 함수 식별자를 넣고 최신 리비전과 상태를 확인합니다. 등록된 리비전이 곧 현재 서비스되는 리비전인 것은 아닙니다.

## 응용과 연계 {#apply}

배포 도구는 새 리비전 상태를 확인한 뒤 엔드포인트의 가중치를 조정합니다. 준비에 실패한 리비전은 트래픽 대상에서 제외합니다.

함께 읽기: [Lambda MicroVMs]({{< relref "resources/lambda-microvms.md" >}}) · [Lambda]({{< relref "resources/lambda.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/lambda-web-functions.md) — 공식 지원표 11번. 구성 설명과 예시는 실행 기록이 아닙니다.
