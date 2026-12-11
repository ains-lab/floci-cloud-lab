---
title: "IAM Access Analyzer"
linkTitle: "신원·권한 · 공식표 045"
description: "누가 내 계정의 자원에 접근할 수 있는지 검토하기 전에 올바른 범위의 권한 분석기가 준비됐는지 봅니다."
role: "protect"
api: "GetAnalyzer"
keywordsText: "신원·권한 실습 리전에 이름이 sharing-check이고 유형이 ACCOUNT인 분석기 하나를 만듭니다. GetAnalyzer에 analyzerName=sharing-check를 넣습니다. analyzer의 name과 type을 보면 선택한 분석기가 어느 이름으로 등록됐고 계정과 조직 중 어디를 기준으로 삼는지 알 수 있습니다. S3 버킷 정책을 배포하는 파이프라인에서 분석기의 이름과 계정 범위를 확인하고, 정책 문법은 별도로 ValidatePolicy에 정책 문서를 넣어 검사합니다. 로컬 문법 검사에서 문제가 없다고 외부 접근까지 차단된 것은 아닙니다. "
weight: 45
url: /resources/iam-access-analyzer.html
---

## 최소 구성 {#setup}

실습 리전에 이름이 sharing-check이고 유형이 ACCOUNT인 분석기 하나를 만듭니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetAnalyzer`에 analyzerName=sharing-check를 넣습니다. analyzer의 name과 type을 보면 선택한 분석기가 어느 이름으로 등록됐고 계정과 조직 중 어디를 기준으로 삼는지 알 수 있습니다.

## 응용과 연계 {#apply}

S3 버킷 정책을 배포하는 파이프라인에서 분석기의 이름과 계정 범위를 확인하고, 정책 문법은 별도로 `ValidatePolicy`에 정책 문서를 넣어 검사합니다. 로컬 문법 검사에서 문제가 없다고 외부 접근까지 차단된 것은 아닙니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [IAM]({{< relref "resources/iam.md" >}}) · [CloudTrail]({{< relref "resources/cloudtrail.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/access-analyzer.md) — 공식 지원표 45번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetAnalyzer` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/accessanalyzer/get-analyzer.html)
