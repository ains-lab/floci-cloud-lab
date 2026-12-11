---
title: "Amazon Macie"
linkTitle: "신원·권한 · 공식표 050"
description: "S3에 저장한 파일에서 민감 정보를 찾는 기능을 쓰기 전에 해당 계정과 리전에서 Macie가 켜져 있는지 확인합니다."
role: "protect"
api: "GetMacieSession"
keywordsText: "신원·권한 실습할 계정과 리전을 하나 정하고 그곳에서 EnableMacie로 Macie를 켭니다. 세션 상태만 조회한다면 S3 파일은 필요 없습니다. GetMacieSession을 활성화한 리전에서 별도 입력 필드 없이 호출합니다. status가 ENABLED인지 봅니다. 한 번도 켜지 않은 계정·리전에서는 ResourceNotFoundException이므로 검사 결과가 비었다는 뜻과 다릅니다. S3 버킷 점검표에 버킷의 계정·리전과 Macie 상태를 함께 기록합니다. 로컬 세션이 활성 상태여도 버킷 안의 파일을 읽거나 민감 정보를 발견했다는 증거는 아닙니다. "
weight: 50
url: /resources/amazon-macie.html
---

## 최소 구성 {#setup}

실습할 계정과 리전을 하나 정하고 그곳에서 `EnableMacie`로 Macie를 켭니다. 세션 상태만 조회한다면 S3 파일은 필요 없습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetMacieSession`을 활성화한 리전에서 별도 입력 필드 없이 호출합니다. status가 ENABLED인지 봅니다. 한 번도 켜지 않은 계정·리전에서는 ResourceNotFoundException이므로 검사 결과가 비었다는 뜻과 다릅니다.

## 응용과 연계 {#apply}

S3 버킷 점검표에 버킷의 계정·리전과 Macie 상태를 함께 기록합니다. 로컬 세션이 활성 상태여도 버킷 안의 파일을 읽거나 민감 정보를 발견했다는 증거는 아닙니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [Security Hub]({{< relref "resources/security-hub.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/macie2.md) — 공식 지원표 50번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetMacieSession` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/macie2/get-macie-session.html)
