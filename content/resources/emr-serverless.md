---
title: "EMR Serverless"
linkTitle: "실행 · 공식표 079"
description: "클러스터를 계속 유지하지 않고 필요할 때 Spark나 Hive 처리 작업을 제출합니다."
role: "run"
api: "GetJobRun"
keywordsText: "실행 애플리케이션, 작업 코드 위치, 실행 역할을 준비하고 제출 후 애플리케이션 ID와 작업 실행 ID를 보관합니다. GetJobRun에 두 ID를 넣고 jobRun.state와 상태 설명을 읽습니다. Floci의 기본 즉시 완료 모드는 처리 코드를 실행하지 않습니다. S3에 쌓인 로그를 집계한 뒤 출력 경로에서 실제 결과를 확인합니다. 실행할 백엔드 없이 반환된 성공 상태를 집계 결과로 쓰지 않습니다. "
weight: 79
url: /resources/emr-serverless.html
---

## 최소 구성 {#setup}

애플리케이션, 작업 코드 위치, 실행 역할을 준비하고 제출 후 애플리케이션 ID와 작업 실행 ID를 보관합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetJobRun`에 두 ID를 넣고 `jobRun.state`와 상태 설명을 읽습니다. Floci의 기본 즉시 완료 모드는 처리 코드를 실행하지 않습니다.

## 응용과 연계 {#apply}

S3에 쌓인 로그를 집계한 뒤 출력 경로에서 실제 결과를 확인합니다. 실행할 백엔드 없이 반환된 성공 상태를 집계 결과로 쓰지 않습니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [EMR]({{< relref "resources/emr.md" >}}) · [EMR on EKS]({{< relref "resources/emr-on-eks.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/emr-serverless.md) — 공식 지원표 79번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetJobRun` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/emr-serverless/get-job-run.html)
