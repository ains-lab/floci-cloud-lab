---
title: "Textract"
linkTitle: "실행 · 공식표 135"
description: "문서 이미지에서 줄이나 단어를 꺼내 검색 가능한 텍스트로 만들 때 씁니다."
role: "run"
api: "DetectDocumentText"
keywordsText: "실행 개인정보 없는 예시 이미지의 바이트 또는 S3 객체를 준비합니다. DetectDocumentText에 문서를 보내 Blocks 중 BlockType이 LINE인 항목의 Text를 읽습니다. 기본 모의 응답은 이미지 판독 정확도를 보여주지 않습니다. S3에 들어온 영수증을 처리할 때 원본 키와 줄 단위 결과를 함께 저장해 사람이 원본을 다시 열어볼 수 있게 합니다. "
weight: 135
url: /resources/textract.html
---

## 최소 구성 {#setup}

개인정보 없는 예시 이미지의 바이트 또는 S3 객체를 준비합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DetectDocumentText`에 문서를 보내 `Blocks` 중 `BlockType`이 `LINE`인 항목의 `Text`를 읽습니다. 기본 모의 응답은 이미지 판독 정확도를 보여주지 않습니다.

## 응용과 연계 {#apply}

S3에 들어온 영수증을 처리할 때 원본 키와 줄 단위 결과를 함께 저장해 사람이 원본을 다시 열어볼 수 있게 합니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [Comprehend]({{< relref "resources/comprehend.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/textract.md) — 공식 지원표 135번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DetectDocumentText` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/textract/detect-document-text.html)
