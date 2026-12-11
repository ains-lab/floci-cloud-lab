---
title: "AWS Service Catalog"
linkTitle: "비용·거버넌스 · 공식표 114"
description: "팀이 승인한 인프라 구성을 제품처럼 골라 배포하도록 할 때 씁니다."
role: "govern"
api: "ListPortfolios"
keywordsText: "비용·거버넌스 포트폴리오에 제품을 담고 사용을 허용할 역할을 연결합니다. 제품은 버전별로 배포 템플릿을 가집니다. ListPortfolios 응답의 PortfolioDetails에서 이름과 ID를 찾습니다. 포트폴리오가 보이는 것과 제품이 이미 배포된 것은 다릅니다. 표준 개발 환경을 CloudFormation 템플릿으로 등록합니다. 팀은 카탈로그에서 버전을 고르고, 운영자는 생성된 스택으로 실제 자원을 추적합니다. "
weight: 114
url: /resources/aws-service-catalog.html
---

## 최소 구성 {#setup}

포트폴리오에 제품을 담고 사용을 허용할 역할을 연결합니다. 제품은 버전별로 배포 템플릿을 가집니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListPortfolios` 응답의 `PortfolioDetails`에서 이름과 ID를 찾습니다. 포트폴리오가 보이는 것과 제품이 이미 배포된 것은 다릅니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws servicecatalog list-portfolios --query "PortfolioDetails[].DisplayName"
```

## 응용과 연계 {#apply}

표준 개발 환경을 CloudFormation 템플릿으로 등록합니다. 팀은 카탈로그에서 버전을 고르고, 운영자는 생성된 스택으로 실제 자원을 추적합니다.

함께 읽기: [CloudFormation]({{< relref "resources/cloudformation.md" >}}) · [Organizations]({{< relref "resources/organizations.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/service-catalog.md) — 공식 지원표 114번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `ListPortfolios` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/servicecatalog/list-portfolios.html)
