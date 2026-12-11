---
title: "BCM Data Exports"
linkTitle: "비용·거버넌스 · 공식표 144"
description: "필요한 비용 데이터만 골라 반복적으로 내보낼 때 씁니다."
role: "govern"
api: "GetExport"
keywordsText: "비용·거버넌스 내보내기 이름, 데이터 질의, S3 목적지와 출력 형식을 정합니다. GetExport에 내보내기 ARN을 주고 Export에서 질의와 목적지 구성을 읽습니다. 구성이 있다고 전송이 끝난 것은 아닙니다. 분석 팀에 필요한 열만 S3로 내보내고 Athena 테이블의 열 순서·자료형을 그 결과와 맞춥니다. "
weight: 144
url: /resources/bcm-data-exports.html
---

## 최소 구성 {#setup}

내보내기 이름, 데이터 질의, S3 목적지와 출력 형식을 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetExport`에 내보내기 ARN을 주고 `Export`에서 질의와 목적지 구성을 읽습니다. 구성이 있다고 전송이 끝난 것은 아닙니다.

## 응용과 연계 {#apply}

분석 팀에 필요한 열만 S3로 내보내고 Athena 테이블의 열 순서·자료형을 그 결과와 맞춥니다.

함께 읽기: [Athena]({{< relref "resources/athena.md" >}}) · [S3]({{< relref "resources/s3.md" >}}) · [Cost and Usage Reports]({{< relref "resources/cost-and-usage-reports.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/bcm-data-exports.md) — 공식 지원표 144번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetExport` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/bcm-data-exports/get-export.html)
