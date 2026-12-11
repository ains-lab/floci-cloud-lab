---
title: "Rekognition"
linkTitle: "실행 · 공식표 137"
description: "사진을 검색할 수 있도록 장면이나 사물에 이름표를 붙일 때 씁니다."
role: "run"
api: "DetectLabels"
keywordsText: "실행 사람이 없는 예시 이미지와 읽을 수 있는 S3 객체 위치 또는 이미지 바이트를 준비합니다. DetectLabels에 이미지를 넣고 Labels에서 Name과 Confidence를 읽습니다. 기본 모의 라벨은 실제 사진을 분류한 결과가 아닙니다. 사진 목록을 만드는 작업자는 객체 키와 라벨을 검색 색인에 함께 기록합니다. 같은 이름의 파일이라도 버전이 다르면 결과를 구분합니다. "
weight: 137
url: /resources/rekognition.html
---

## 최소 구성 {#setup}

사람이 없는 예시 이미지와 읽을 수 있는 S3 객체 위치 또는 이미지 바이트를 준비합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DetectLabels`에 이미지를 넣고 `Labels`에서 `Name`과 `Confidence`를 읽습니다. 기본 모의 라벨은 실제 사진을 분류한 결과가 아닙니다.

## 응용과 연계 {#apply}

사진 목록을 만드는 작업자는 객체 키와 라벨을 검색 색인에 함께 기록합니다. 같은 이름의 파일이라도 버전이 다르면 결과를 구분합니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [OpenSearch]({{< relref "resources/opensearch.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/rekognition.md) — 공식 지원표 137번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DetectLabels` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/rekognition/detect-labels.html)
