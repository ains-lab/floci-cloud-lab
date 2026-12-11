---
title: "OpenSearch"
linkTitle: "데이터 · 공식표 093"
description: "문서를 텍스트로 검색하거나 로그를 필드별로 찾는 검색 서비스를 운영할 때 씁니다."
role: "data"
api: "DescribeDomain"
keywordsText: "데이터 도메인과 접근 정책, 색인에 넣을 문서의 ID와 필드를 정합니다. 도메인 관리와 문서 검색은 다른 API입니다. DescribeDomain에 도메인 이름을 주고 DomainStatus에서 엔진과 접속 주소를 확인합니다. 주소가 있다는 것만으로 색인에 문서가 들어간 것은 아닙니다. 작업자가 S3 원문 키를 문서 ID에 연결해 색인하고 같은 ID로 검색합니다. 원문 삭제 시 색인 문서도 정리합니다. "
weight: 93
url: /resources/opensearch.html
---

## 최소 구성 {#setup}

도메인과 접근 정책, 색인에 넣을 문서의 ID와 필드를 정합니다. 도메인 관리와 문서 검색은 다른 API입니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeDomain`에 도메인 이름을 주고 `DomainStatus`에서 엔진과 접속 주소를 확인합니다. 주소가 있다는 것만으로 색인에 문서가 들어간 것은 아닙니다.

## 응용과 연계 {#apply}

작업자가 S3 원문 키를 문서 ID에 연결해 색인하고 같은 ID로 검색합니다. 원문 삭제 시 색인 문서도 정리합니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [Data Firehose]({{< relref "resources/data-firehose.md" >}}) · [Rekognition]({{< relref "resources/rekognition.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/opensearch.md) — 공식 지원표 93번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeDomain` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/opensearch/describe-domain.html)
