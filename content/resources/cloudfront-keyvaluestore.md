---
title: "CloudFront KeyValueStore"
linkTitle: "데이터 · 공식표 127"
description: "엣지 함수가 간단한 매핑 값을 읽어서 요청을 바꿔야 할 때 씁니다."
role: "data"
api: "GetKey"
keywordsText: "데이터 키·값 저장소와 예시 키를 준비합니다. 엣지에서 사용하려면 CloudFront Functions에 저장소를 연결합니다. GetKey에 저장소 ARN과 키를 전달해 Value를 읽습니다. 없는 키와 값이 빈 문자열인 키를 구분합니다. 예전 경로를 키, 새 경로를 값으로 보관합니다. CloudFront 함수는 매핑이 있는 요청만 리디렉션하고 나머지는 원본으로 보냅니다. "
weight: 127
url: /resources/cloudfront-keyvaluestore.html
---

## 최소 구성 {#setup}

키·값 저장소와 예시 키를 준비합니다. 엣지에서 사용하려면 CloudFront Functions에 저장소를 연결합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetKey`에 저장소 ARN과 키를 전달해 `Value`를 읽습니다. 없는 키와 값이 빈 문자열인 키를 구분합니다.

## 응용과 연계 {#apply}

예전 경로를 키, 새 경로를 값으로 보관합니다. CloudFront 함수는 매핑이 있는 요청만 리디렉션하고 나머지는 원본으로 보냅니다.

함께 읽기: [CloudFront]({{< relref "resources/cloudfront.md" >}}) · [S3]({{< relref "resources/s3.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/cloudfront.md?plain=1#L297) — 공식 지원표 127번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetKey` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/cloudfront-keyvaluestore/get-key.html)
