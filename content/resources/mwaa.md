---
title: "MWAA"
linkTitle: "조정 · 공식표 066"
description: "매일 파일을 모은 뒤 보고서를 만드는 것처럼 순서가 있는 작업을 예약할 때 Airflow가 어느 파일에서 작업 순서를 읽는지 확인합니다."
role: "coordinate"
api: "GetEnvironment"
keywordsText: "조정 Airflow 실행 역할, 서브넷 두 개와 보안 그룹 하나, 작업 정의 파일을 둘 S3 버킷을 준비합니다. 이를 사용하는 환경 nightly-report를 만들고 버킷 안의 작업 경로를 dags로 지정합니다. GetEnvironment에 Name=nightly-report를 넣습니다. Environment에서 Status와 SourceBucketArn, DagS3Path를 읽으면 환경 상태와 작업 파일을 찾을 위치를 알 수 있습니다. 배포 도구가 보고서 작업 파일을 S3의 dags/report.py에 올리면 실제 Airflow 환경이 동기화한 뒤 해당 작업 ID가 보이는지 확인합니다. 모의 모드는 AVAILABLE이어도 스케줄러가 실행되지 않습니다. "
weight: 66
url: /resources/mwaa.html
---

## 최소 구성 {#setup}

Airflow 실행 역할, 서브넷 두 개와 보안 그룹 하나, 작업 정의 파일을 둘 S3 버킷을 준비합니다. 이를 사용하는 환경 nightly-report를 만들고 버킷 안의 작업 경로를 dags로 지정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetEnvironment`에 Name=nightly-report를 넣습니다. Environment에서 Status와 SourceBucketArn, DagS3Path를 읽으면 환경 상태와 작업 파일을 찾을 위치를 알 수 있습니다.

## 응용과 연계 {#apply}

배포 도구가 보고서 작업 파일을 S3의 dags/report.py에 올리면 실제 Airflow 환경이 동기화한 뒤 해당 작업 ID가 보이는지 확인합니다. 모의 모드는 AVAILABLE이어도 스케줄러가 실행되지 않습니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [Glue]({{< relref "resources/glue.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/mwaa.md) — 공식 지원표 66번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetEnvironment` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/mwaa/get-environment.html)
