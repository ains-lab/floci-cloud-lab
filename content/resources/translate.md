---
title: "Translate"
linkTitle: "실행 · 공식표 138"
description: "앱의 안내문을 다른 언어로 보여줄 때 씁니다."
role: "run"
api: "TranslateText"
keywordsText: "실행 합성 원문, 원본 언어 코드, 대상 언어 코드를 지정합니다. TranslateText에 Text, SourceLanguageCode, TargetLanguageCode를 넣고 TranslatedText를 읽습니다. 기본 로컬 모드는 원문을 그대로 돌려줄 수 있습니다. 콘텐츠 앱이 문구 ID와 대상 언어를 키로 결과를 보관하면 언어별 안내문을 다시 찾을 수 있습니다. 배포 전에는 사람이 번역을 검수합니다. "
weight: 138
url: /resources/translate.html
---

## 최소 구성 {#setup}

합성 원문, 원본 언어 코드, 대상 언어 코드를 지정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`TranslateText`에 `Text`, `SourceLanguageCode`, `TargetLanguageCode`를 넣고 `TranslatedText`를 읽습니다. 기본 로컬 모드는 원문을 그대로 돌려줄 수 있습니다.

## 응용과 연계 {#apply}

콘텐츠 앱이 문구 ID와 대상 언어를 키로 결과를 보관하면 언어별 안내문을 다시 찾을 수 있습니다. 배포 전에는 사람이 번역을 검수합니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [DynamoDB]({{< relref "resources/dynamodb.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/translate.md) — 공식 지원표 138번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `TranslateText` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/translate/translate-text.html)
