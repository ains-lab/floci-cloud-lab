---
title: "Transcribe"
linkTitle: "실행 · 공식표 139"
description: "긴 음성을 비동기로 문자화할 때 작업 이름으로 진행 상황을 추적합니다."
role: "run"
api: "GetTranscriptionJob"
keywordsText: "실행 S3에 저장한 합성 음성, 언어 설정, 전사 작업 이름을 준비합니다. GetTranscriptionJob으로 작업 이름을 조회하고 TranscriptionJobStatus를 읽습니다. 완료 상태라면 결과 위치도 봅니다. 로컬 모의 완료는 실제 전사가 아닙니다. 회의 기록 앱은 녹음 키와 작업 이름을 연결합니다. 결과 파일을 실제로 읽은 뒤에만 검색 색인에 문장을 추가합니다. "
weight: 139
url: /resources/transcribe.html
---

## 최소 구성 {#setup}

S3에 저장한 합성 음성, 언어 설정, 전사 작업 이름을 준비합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetTranscriptionJob`으로 작업 이름을 조회하고 `TranscriptionJobStatus`를 읽습니다. 완료 상태라면 결과 위치도 봅니다. 로컬 모의 완료는 실제 전사가 아닙니다.

## 응용과 연계 {#apply}

회의 기록 앱은 녹음 키와 작업 이름을 연결합니다. 결과 파일을 실제로 읽은 뒤에만 검색 색인에 문장을 추가합니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [OpenSearch]({{< relref "resources/opensearch.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/transcribe.md) — 공식 지원표 139번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetTranscriptionJob` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/transcribe/get-transcription-job.html)
