---
title: "SES"
linkTitle: "조정 · 공식표 091"
description: "같은 형식으로 보내는 안내 메일의 제목과 본문을 템플릿으로 관리합니다."
role: "coordinate"
api: "GetTemplate"
keywordsText: "조정 템플릿 이름, 제목·텍스트 또는 HTML 본문, 대체할 변수 이름을 정합니다. GetTemplate에 이름을 넣고 Template.SubjectPart와 본문에서 변수를 확인합니다. 템플릿 조회로 메일이 발송되지는 않습니다. 주문 알림 작업자가 주문 번호를 변수에 채워 넣습니다. 누락된 값과 SES 발신자 검증 상태를 점검한 뒤 시험용 수신처로만 보냅니다. "
weight: 91
url: /resources/ses.html
---

## 최소 구성 {#setup}

템플릿 이름, 제목·텍스트 또는 HTML 본문, 대체할 변수 이름을 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetTemplate`에 이름을 넣고 `Template.SubjectPart`와 본문에서 변수를 확인합니다. 템플릿 조회로 메일이 발송되지는 않습니다.

## 응용과 연계 {#apply}

주문 알림 작업자가 주문 번호를 변수에 채워 넣습니다. 누락된 값과 SES 발신자 검증 상태를 점검한 뒤 시험용 수신처로만 보냅니다.

함께 읽기: [SES v2]({{< relref "resources/ses-v2.md" >}}) · [SNS]({{< relref "resources/sns.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/ses.md) — 공식 지원표 91번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetTemplate` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/ses/get-template.html)
