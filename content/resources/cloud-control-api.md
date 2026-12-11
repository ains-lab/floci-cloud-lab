---
title: "Cloud Control API"
linkTitle: "구성·변경 · 공식표 032"
description: "여러 종류의 인프라 자원에서 현재 속성을 한 가지 형식으로 읽고 싶을 때 씁니다."
role: "configure"
api: "GetResource"
keywordsText: "구성·변경 지원되는 CloudFormation 자원 유형과 해당 자원의 실제 식별자를 준비합니다. 유형마다 식별자 형식이 다릅니다. GetResource에 TypeName과 Identifier를 넣어 ResourceDescription.Properties의 JSON 문자열을 해석합니다. 인프라 점검 도구가 수집한 속성을 CloudFormation 템플릿의 기대값과 대조합니다. 지원하지 않는 자원 유형은 해당 서비스 API를 사용합니다. "
weight: 32
url: /resources/cloud-control-api.html
---

## 최소 구성 {#setup}

지원되는 CloudFormation 자원 유형과 해당 자원의 실제 식별자를 준비합니다. 유형마다 식별자 형식이 다릅니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetResource`에 `TypeName`과 `Identifier`를 넣어 `ResourceDescription.Properties`의 JSON 문자열을 해석합니다.

## 응용과 연계 {#apply}

인프라 점검 도구가 수집한 속성을 CloudFormation 템플릿의 기대값과 대조합니다. 지원하지 않는 자원 유형은 해당 서비스 API를 사용합니다.

함께 읽기: [CloudFormation]({{< relref "resources/cloudformation.md" >}}) · [AWS Config]({{< relref "resources/aws-config.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/cloudcontrol.md) — 공식 지원표 32번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetResource` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/cloudcontrol/get-resource.html)
