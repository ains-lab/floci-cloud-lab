---
title: "Lightsail"
linkTitle: "실행 · 공식표 085"
description: "작은 웹 서버를 이미지와 정액형 사양 묶음으로 간단히 준비할 때 씁니다."
role: "run"
api: "create-instances"
keywordsText: "실행 인스턴스 이름, 가용 영역, 기본 이미지인 블루프린트 ID와 사양인 번들 ID를 고릅니다. CreateInstances(CLI create-instances)에 이름·영역·두 ID를 지정하고 operations의 상태를 봅니다. 로컬 지원 범위 밖 기능은 오류를 반환할 수 있습니다. 웹 서비스를 연결할 때 생성 요청의 작업 ID를 추적한 뒤 인스턴스 주소와 DNS 레코드를 맞춥니다. 생성 접수만으로 웹 응답이 보장되지는 않습니다. "
weight: 85
url: /resources/lightsail.html
---

## 최소 구성 {#setup}

인스턴스 이름, 가용 영역, 기본 이미지인 블루프린트 ID와 사양인 번들 ID를 고릅니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`CreateInstances`(CLI `create-instances`)에 이름·영역·두 ID를 지정하고 `operations`의 상태를 봅니다. 로컬 지원 범위 밖 기능은 오류를 반환할 수 있습니다.

## 응용과 연계 {#apply}

웹 서비스를 연결할 때 생성 요청의 작업 ID를 추적한 뒤 인스턴스 주소와 DNS 레코드를 맞춥니다. 생성 접수만으로 웹 응답이 보장되지는 않습니다.

함께 읽기: [EC2]({{< relref "resources/ec2.md" >}}) · [Route53]({{< relref "resources/route53.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/lightsail.md) — 공식 지원표 85번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `CreateInstances` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/lightsail/create-instances.html)
