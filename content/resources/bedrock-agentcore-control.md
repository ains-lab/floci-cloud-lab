---
title: "Bedrock AgentCore Control"
linkTitle: "실행 · 공식표 099"
description: "에이전트 코드를 어느 실행 환경과 버전으로 배포했는지 관리합니다."
role: "run"
api: "GetAgentRuntime"
keywordsText: "실행 런타임 이름, 배포물, 실행 역할과 네트워크 구성을 준비합니다. 실행 환경 설정과 개별 대화 요청은 구분합니다. GetAgentRuntime에 런타임 ID와 필요하면 버전을 넣어 ARN과 상태를 봅니다. 로컬에서 구성이 존재해도 에이전트가 실행된 것은 아닙니다. 호출 앱에는 확인한 런타임 ARN을 전달합니다. Bedrock AgentCore로 보낼 세션 ID와 입력 본문은 개별 요청에서 만듭니다. "
weight: 99
url: /resources/bedrock-agentcore-control.html
---

## 최소 구성 {#setup}

런타임 이름, 배포물, 실행 역할과 네트워크 구성을 준비합니다. 실행 환경 설정과 개별 대화 요청은 구분합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetAgentRuntime`에 런타임 ID와 필요하면 버전을 넣어 ARN과 상태를 봅니다. 로컬에서 구성이 존재해도 에이전트가 실행된 것은 아닙니다.

## 응용과 연계 {#apply}

호출 앱에는 확인한 런타임 ARN을 전달합니다. Bedrock AgentCore로 보낼 세션 ID와 입력 본문은 개별 요청에서 만듭니다.

함께 읽기: [Bedrock AgentCore]({{< relref "resources/bedrock-agentcore.md" >}}) · [Amazon Bedrock]({{< relref "resources/amazon-bedrock.md" >}}) · [Bedrock Runtime]({{< relref "resources/bedrock-runtime.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/bedrock-agentcore.md) — 공식 지원표 99번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetAgentRuntime` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/get-agent-runtime.html)
