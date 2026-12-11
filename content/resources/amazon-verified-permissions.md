---
title: "Amazon Verified Permissions"
linkTitle: "신원·권한 · 공식표 052"
description: "문서 열람처럼 앱 안에서 누가 어떤 작업을 해도 되는지 결정할 규칙을 모아 두고 싶을 때 씁니다."
role: "protect"
api: "GetPolicyStore"
keywordsText: "신원·권한 문서 앱용 정책 저장소 하나를 validationSettings.mode=OFF로 만들고 생성 응답의 policyStoreId를 기록합니다. 저장소 설정만 볼 때는 개별 정책이 없어도 됩니다. GetPolicyStore에 방금 만든 문서 앱의 policyStoreId를 넣습니다. validationSettings.mode가 OFF이면 정책을 저장할 때 미리 정의한 형식에 맞는지 엄격하게 검사하지 않는다는 뜻이지, 모든 요청을 허용한다는 뜻이 아닙니다. 문서 API에서 열람 여부를 결정하려면 저장소에 열람 정책을 등록한 뒤 IsAuthorized에 같은 저장소 ID, 사용자, 읽기 작업과 문서 ID를 보냅니다. API는 저장소 설정이 아니라 decision이 ALLOW인지 보고 문서를 반환합니다. "
weight: 52
url: /resources/amazon-verified-permissions.html
---

## 최소 구성 {#setup}

문서 앱용 정책 저장소 하나를 validationSettings.mode=OFF로 만들고 생성 응답의 policyStoreId를 기록합니다. 저장소 설정만 볼 때는 개별 정책이 없어도 됩니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetPolicyStore`에 방금 만든 문서 앱의 policyStoreId를 넣습니다. validationSettings.mode가 OFF이면 정책을 저장할 때 미리 정의한 형식에 맞는지 엄격하게 검사하지 않는다는 뜻이지, 모든 요청을 허용한다는 뜻이 아닙니다.

## 응용과 연계 {#apply}

문서 API에서 열람 여부를 결정하려면 저장소에 열람 정책을 등록한 뒤 `IsAuthorized`에 같은 저장소 ID, 사용자, 읽기 작업과 문서 ID를 보냅니다. API는 저장소 설정이 아니라 decision이 ALLOW인지 보고 문서를 반환합니다.

함께 읽기: [Cognito]({{< relref "resources/cognito.md" >}}) · [API Gateway v1]({{< relref "resources/api-gateway-v1.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/verifiedpermissions.md) — 공식 지원표 52번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetPolicyStore` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/verifiedpermissions/get-policy-store.html)
