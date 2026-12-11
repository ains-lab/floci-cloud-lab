---
title: "Comprehend"
linkTitle: "실행 · 공식표 136"
description: "문의 텍스트에서 감정 분류 결과를 얻어 검토 순서를 정할 때 씁니다."
role: "run"
api: "DetectSentiment"
keywordsText: "실행 지원 언어의 합성 문장과 해당 언어 코드를 준비합니다. DetectSentiment에 문장과 LanguageCode를 넣고 Sentiment와 SentimentScore를 확인합니다. 모의 분류로 모델 정확도를 평가할 수는 없습니다. 상담 앱은 문의 ID와 분류를 검토 큐에 전달할 수 있습니다. 점수가 낮거나 문맥이 모호한 문의는 사람이 원문을 읽고 판단합니다. "
weight: 136
url: /resources/comprehend.html
---

## 최소 구성 {#setup}

지원 언어의 합성 문장과 해당 언어 코드를 준비합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DetectSentiment`에 문장과 `LanguageCode`를 넣고 `Sentiment`와 `SentimentScore`를 확인합니다. 모의 분류로 모델 정확도를 평가할 수는 없습니다.

## 응용과 연계 {#apply}

상담 앱은 문의 ID와 분류를 검토 큐에 전달할 수 있습니다. 점수가 낮거나 문맥이 모호한 문의는 사람이 원문을 읽고 판단합니다.

함께 읽기: [Textract]({{< relref "resources/textract.md" >}}) · [S3]({{< relref "resources/s3.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/comprehend.md) — 공식 지원표 136번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DetectSentiment` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/comprehend/detect-sentiment.html)
