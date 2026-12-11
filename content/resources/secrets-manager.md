---
title: "Secrets Manager"
linkTitle: "신원·권한 · 공식표 028"
description: "데이터베이스 접속 비밀처럼 교체해야 하는 값을 코드와 분리해 보관합니다."
role: "protect"
api: "GetSecretValue"
keywordsText: "신원·권한 실습용 가짜 값, 비밀 이름, 버전을 고르는 단계 이름을 정합니다. 읽을 역할에는 필요한 비밀만 허용합니다. GetSecretValue에 비밀 ID와 필요하면 VersionStage를 주고 버전 ID를 비교합니다. 실제 비밀 값은 화면이나 로그에 출력하지 않습니다. 앱이 기본 단계의 값을 읽는 동안 점검자가 후보 단계를 확인합니다. RDS 연결 검증을 마친 뒤에만 현재 단계를 후보로 옮깁니다. "
weight: 28
url: /resources/secrets-manager.html
---

## 최소 구성 {#setup}

실습용 가짜 값, 비밀 이름, 버전을 고르는 단계 이름을 정합니다. 읽을 역할에는 필요한 비밀만 허용합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetSecretValue`에 비밀 ID와 필요하면 `VersionStage`를 주고 버전 ID를 비교합니다. 실제 비밀 값은 화면이나 로그에 출력하지 않습니다.

## 응용과 연계 {#apply}

앱이 기본 단계의 값을 읽는 동안 점검자가 후보 단계를 확인합니다. RDS 연결 검증을 마친 뒤에만 현재 단계를 후보로 옮깁니다.

함께 읽기: [RDS]({{< relref "resources/rds.md" >}}) · [KMS]({{< relref "resources/kms.md" >}}) · [S3]({{< relref "resources/s3.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/secrets-manager.md) — 공식 지원표 28번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetSecretValue` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/secretsmanager/get-secret-value.html)
- [실제 기록 · 실습 18 · 새 설정을 검증한 뒤 현재 시크릿으로 승격하기]({{< relref "lab-18-secret-promotion.md" >}})
