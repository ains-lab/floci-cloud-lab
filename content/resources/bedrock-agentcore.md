---
title: "Bedrock AgentCore"
linkTitle: "실행 · 공식표 100"
description: "배포된 에이전트 런타임에 세션을 지정해 요청을 보낼 때 쓰는 호출 API입니다."
role: "run"
api: "InvokeAgentRuntime"
keywordsText: "실행 런타임 ARN, 세션 식별자, 런타임이 받기로 한 본문 형식을 준비합니다. InvokeAgentRuntime에 런타임 ARN과 테스트 본문을 전달해 응답 본문과 콘텐츠 유형을 읽습니다. Floci의 모의 응답은 에이전트 도구 실행 결과가 아닙니다. 상담 앱은 세션 ID로 후속 질문을 같은 대화에 연결합니다. AgentCore Control의 런타임 버전과 앱이 실제 호출한 대상을 함께 기록합니다. "
weight: 100
url: /resources/bedrock-agentcore.html
---

## 최소 구성 {#setup}

런타임 ARN, 세션 식별자, 런타임이 받기로 한 본문 형식을 준비합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`InvokeAgentRuntime`에 런타임 ARN과 테스트 본문을 전달해 응답 본문과 콘텐츠 유형을 읽습니다. Floci의 모의 응답은 에이전트 도구 실행 결과가 아닙니다.

## 응용과 연계 {#apply}

상담 앱은 세션 ID로 후속 질문을 같은 대화에 연결합니다. AgentCore Control의 런타임 버전과 앱이 실제 호출한 대상을 함께 기록합니다.

함께 읽기: [Amazon Bedrock]({{< relref "resources/amazon-bedrock.md" >}}) · [Bedrock Runtime]({{< relref "resources/bedrock-runtime.md" >}}) · [Bedrock AgentCore Control]({{< relref "resources/bedrock-agentcore-control.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/bedrock-agentcore.md) — 공식 지원표 100번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `InvokeAgentRuntime` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore/invoke-agent-runtime.html)
