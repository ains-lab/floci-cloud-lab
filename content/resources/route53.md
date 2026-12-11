---
title: "Route53"
linkTitle: "연결 · 공식표 128"
description: "도메인 이름에 어떤 DNS 응답을 줄지 직접 관리할 때 씁니다."
role: "connect"
api: "GetHostedZone"
keywordsText: "연결 호스팅 영역과 그 안의 레코드를 준비합니다. 공개 영역인지 VPC 전용 영역인지 먼저 정합니다. GetHostedZone에 영역 ID를 넣고 HostedZone.Name과 Config.PrivateZone을 읽습니다. 개별 레코드는 ListResourceRecordSets로 확인합니다. 앱 도메인에 로드 밸런서를 가리키는 별칭 레코드를 둡니다. 영역에서 본 설정과 클라이언트가 실제 받은 DNS 응답은 따로 확인합니다. "
weight: 128
url: /resources/route53.html
---

## 최소 구성 {#setup}

호스팅 영역과 그 안의 레코드를 준비합니다. 공개 영역인지 VPC 전용 영역인지 먼저 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetHostedZone`에 영역 ID를 넣고 `HostedZone.Name`과 `Config.PrivateZone`을 읽습니다. 개별 레코드는 `ListResourceRecordSets`로 확인합니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws route53 list-hosted-zones --query "HostedZones[].Name"
```

## 응용과 연계 {#apply}

앱 도메인에 로드 밸런서를 가리키는 별칭 레코드를 둡니다. 영역에서 본 설정과 클라이언트가 실제 받은 DNS 응답은 따로 확인합니다.

함께 읽기: [Global Accelerator]({{< relref "resources/global-accelerator.md" >}}) · [ELB v2]({{< relref "resources/elb-v2.md" >}}) · [Lightsail]({{< relref "resources/lightsail.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/route53.md) — 공식 지원표 128번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetHostedZone` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/route53/get-hosted-zone.html)
- [실제 기록 · 실습 22 · DNS 카나리 설정을 바꾸고 원래 레코드로 되돌리기]({{< relref "lab-22-dns-canary.md" >}})
