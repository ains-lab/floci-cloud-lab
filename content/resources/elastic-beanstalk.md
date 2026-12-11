---
title: "Elastic Beanstalk"
linkTitle: "구성·변경 · 공식표 107"
description: "앱 패키지를 올리면 배포용 서버 환경을 함께 관리해 주는 방식이 필요할 때 씁니다."
role: "configure"
api: "DescribeApplicationVersions"
keywordsText: "구성·변경 애플리케이션, 배포 버전, 실행 환경을 구분하고 소스 번들의 위치를 준비합니다. DescribeApplicationVersions에 앱 이름을 넣어 ApplicationVersions의 버전 라벨과 소스 번들을 읽습니다. 등록된 버전이 운영 중이라는 뜻은 아닙니다. S3의 특정 번들로 등록한 버전을 테스트 환경에 배포합니다. 운영 승격 전 환경이 가리키는 버전 라벨과 응답을 확인합니다. "
weight: 107
url: /resources/elastic-beanstalk.html
---

## 최소 구성 {#setup}

애플리케이션, 배포 버전, 실행 환경을 구분하고 소스 번들의 위치를 준비합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeApplicationVersions`에 앱 이름을 넣어 `ApplicationVersions`의 버전 라벨과 소스 번들을 읽습니다. 등록된 버전이 운영 중이라는 뜻은 아닙니다.

## 응용과 연계 {#apply}

S3의 특정 번들로 등록한 버전을 테스트 환경에 배포합니다. 운영 승격 전 환경이 가리키는 버전 라벨과 응답을 확인합니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [Auto Scaling]({{< relref "resources/auto-scaling.md" >}}) · [ELB v2]({{< relref "resources/elb-v2.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/elastic-beanstalk.md) — 공식 지원표 107번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeApplicationVersions` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/elasticbeanstalk/describe-application-versions.html)
