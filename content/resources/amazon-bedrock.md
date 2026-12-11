---
title: "Amazon Bedrock"
linkTitle: "실행 · 공식표 097"
description: "어떤 기반 모델이 있고 무엇을 입력·출력할 수 있는지 확인해 호출 대상을 고릅니다."
role: "run"
api: "ListFoundationModels"
keywordsText: "실행 리전과 필요한 입력·출력 종류를 정합니다. 모델 목록을 보는 권한과 모델을 호출하는 권한은 다릅니다. ListFoundationModels 결과의 modelSummaries에서 modelId, 제공자와 입출력 유형을 대조합니다. 목록 조회는 모델 실행이 아닙니다. 선택한 모델 ID를 Bedrock Runtime으로 넘깁니다. 채팅이나 이미지처럼 앱이 보낼 형식을 해당 모델이 받는지도 별도 확인합니다. "
weight: 97
url: /resources/amazon-bedrock.html
---

## 최소 구성 {#setup}

리전과 필요한 입력·출력 종류를 정합니다. 모델 목록을 보는 권한과 모델을 호출하는 권한은 다릅니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListFoundationModels` 결과의 `modelSummaries`에서 `modelId`, 제공자와 입출력 유형을 대조합니다. 목록 조회는 모델 실행이 아닙니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws bedrock list-foundation-models --query "modelSummaries[].modelId"
```

## 응용과 연계 {#apply}

선택한 모델 ID를 Bedrock Runtime으로 넘깁니다. 채팅이나 이미지처럼 앱이 보낼 형식을 해당 모델이 받는지도 별도 확인합니다.

함께 읽기: [Bedrock Runtime]({{< relref "resources/bedrock-runtime.md" >}}) · [Bedrock AgentCore Control]({{< relref "resources/bedrock-agentcore-control.md" >}}) · [Bedrock AgentCore]({{< relref "resources/bedrock-agentcore.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/bedrock.md) — 공식 지원표 97번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `ListFoundationModels` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/bedrock/list-foundation-models.html)
