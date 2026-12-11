---
title: "Bedrock Runtime"
linkTitle: "실행 · 공식표 098"
description: "앱이 선택한 모델에 메시지를 보내고 응답을 받을 때 쓰는 실행 API입니다."
role: "run"
api: "Converse"
keywordsText: "실행 지원되는 모델 ID, 대화 메시지, 호출 권한을 준비합니다. Floci에서 기본 모드와 추론 백엔드를 연결한 모드를 구분합니다. Converse에 모델 ID와 사용자 메시지를 넣어 output.message.content와 stopReason을 읽습니다. 기본 모드의 고정 응답으로는 모델 품질을 판단할 수 없습니다. Amazon Bedrock 목록에서 고른 ID를 대화 앱에 연결합니다. 연동 시험에서는 응답 파싱을, 실제 모델 평가에서는 답의 정확도를 따로 확인합니다. "
weight: 98
url: /resources/bedrock-runtime.html
---

## 최소 구성 {#setup}

지원되는 모델 ID, 대화 메시지, 호출 권한을 준비합니다. Floci에서 기본 모드와 추론 백엔드를 연결한 모드를 구분합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`Converse`에 모델 ID와 사용자 메시지를 넣어 `output.message.content`와 `stopReason`을 읽습니다. 기본 모드의 고정 응답으로는 모델 품질을 판단할 수 없습니다.

## 응용과 연계 {#apply}

Amazon Bedrock 목록에서 고른 ID를 대화 앱에 연결합니다. 연동 시험에서는 응답 파싱을, 실제 모델 평가에서는 답의 정확도를 따로 확인합니다.

함께 읽기: [Amazon Bedrock]({{< relref "resources/amazon-bedrock.md" >}}) · [Bedrock AgentCore Control]({{< relref "resources/bedrock-agentcore-control.md" >}}) · [Bedrock AgentCore]({{< relref "resources/bedrock-agentcore.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/bedrock-runtime.md) — 공식 지원표 98번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `Converse` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/bedrock-runtime/converse.html)
- [실제 기록 · 실습 11 · 목록 조회와 실제 실행 구분하기]({{< relref "lab-11-api-boundaries.md" >}})
