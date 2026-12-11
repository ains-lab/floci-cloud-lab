---
title: "CloudFront"
linkTitle: "연결 · 공식표 126"
description: "사용자 가까이에서 콘텐츠를 재사용하되 어느 요청끼리 캐시를 공유할지 정할 때 씁니다."
role: "connect"
api: "GetDistributionConfig"
keywordsText: "연결 원본, 배포, 기본 캐시 동작을 준비합니다. 경로나 쿼리마다 달라지는 응답은 캐시 정책으로 구분합니다. 배포 ID로 GetDistributionConfig를 호출해 Origins와 DefaultCacheBehavior를 대조합니다. 설정만으로 캐시 적중률은 알 수 없습니다. S3 원본의 다국어 문서를 배포할 때 언어를 구별하는 쿼리만 캐시 키에 넣어 서로 다른 언어의 응답이 섞이지 않게 합니다. "
weight: 126
url: /resources/cloudfront.html
---

## 최소 구성 {#setup}

원본, 배포, 기본 캐시 동작을 준비합니다. 경로나 쿼리마다 달라지는 응답은 캐시 정책으로 구분합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

배포 ID로 `GetDistributionConfig`를 호출해 `Origins`와 `DefaultCacheBehavior`를 대조합니다. 설정만으로 캐시 적중률은 알 수 없습니다.

## 응용과 연계 {#apply}

S3 원본의 다국어 문서를 배포할 때 언어를 구별하는 쿼리만 캐시 키에 넣어 서로 다른 언어의 응답이 섞이지 않게 합니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [ACM]({{< relref "resources/acm.md" >}}) · [ELB v2]({{< relref "resources/elb-v2.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/cloudfront.md) — 공식 지원표 126번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetDistributionConfig` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/cloudfront/get-distribution-config.html)
- [실제 기록 · 실습 71 · CloudFront 캐시 키에서 추적값만 제외하기]({{< relref "lab-71-cdn-cache-key.md" >}})
