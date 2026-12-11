---
title: "Cost and Usage Reports"
linkTitle: "비용·거버넌스 · 공식표 142"
description: "비용·사용량의 상세 내역을 파일로 받아 회계나 분석에 넘길 때 씁니다."
role: "govern"
api: "DescribeReportDefinitions"
keywordsText: "비용·거버넌스 보고서 이름, S3 목적지와 경로, 시간 단위와 형식을 정합니다. DescribeReportDefinitions 결과의 ReportDefinitions에서 버킷·접두사·시간 단위를 읽습니다. 정의 조회와 파일 도착은 별개입니다. Athena로 비용을 집계하기 전 보고서가 가리키는 S3 경로에 해당 기간의 파일이 실제로 있는지 확인합니다. "
weight: 142
url: /resources/cost-and-usage-reports.html
---

## 최소 구성 {#setup}

보고서 이름, S3 목적지와 경로, 시간 단위와 형식을 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeReportDefinitions` 결과의 `ReportDefinitions`에서 버킷·접두사·시간 단위를 읽습니다. 정의 조회와 파일 도착은 별개입니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws cur describe-report-definitions --query "ReportDefinitions[].S3Bucket"
```

## 응용과 연계 {#apply}

Athena로 비용을 집계하기 전 보고서가 가리키는 S3 경로에 해당 기간의 파일이 실제로 있는지 확인합니다.

함께 읽기: [Athena]({{< relref "resources/athena.md" >}}) · [S3]({{< relref "resources/s3.md" >}}) · [BCM Data Exports]({{< relref "resources/bcm-data-exports.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/cur.md) — 공식 지원표 142번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeReportDefinitions` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/cur/describe-report-definitions.html)
