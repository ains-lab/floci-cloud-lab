---
title: "AWS Marketplace"
linkTitle: "비용·거버넌스 · 공식표 119"
description: "마켓플레이스 상품 정보 변경을 비동기 요청으로 제출한 뒤 진행 상태를 살필 때 씁니다."
role: "govern"
api: "DescribeChangeSet"
keywordsText: "비용·거버넌스 카탈로그 이름, 대상 상품, 제출한 변경 세트 ID가 필요합니다. 학습에는 모의 상품만 씁니다. DescribeChangeSet에 카탈로그와 변경 세트 ID를 넣고 Status를 읽습니다. 실패했다면 변경별 오류 설명을 확인합니다. 상품 릴리스 도구가 변경 세트 ID를 저장해 완료 전까지 다음 게시 절차를 보류할 수 있습니다. 로컬 상태 변경은 실제 판매가 아닙니다. "
weight: 119
url: /resources/aws-marketplace.html
---

## 최소 구성 {#setup}

카탈로그 이름, 대상 상품, 제출한 변경 세트 ID가 필요합니다. 학습에는 모의 상품만 씁니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeChangeSet`에 카탈로그와 변경 세트 ID를 넣고 `Status`를 읽습니다. 실패했다면 변경별 오류 설명을 확인합니다.

## 응용과 연계 {#apply}

상품 릴리스 도구가 변경 세트 ID를 저장해 완료 전까지 다음 게시 절차를 보류할 수 있습니다. 로컬 상태 변경은 실제 판매가 아닙니다.

함께 읽기: [EventBridge]({{< relref "resources/eventbridge.md" >}}) · [SNS]({{< relref "resources/sns.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/marketplace.md) — 공식 지원표 119번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeChangeSet` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/marketplace-catalog/describe-change-set.html)
