---
title: "Cloud Map"
linkTitle: "연결 · 공식표 132"
description: "주소가 바뀌는 서비스 인스턴스를 고정된 이름으로 찾게 할 때 씁니다."
role: "connect"
api: "GetService"
keywordsText: "연결 네임스페이스, 서비스 이름, 등록할 인스턴스와 주소 속성을 준비합니다. GetService에 서비스 ID를 넣어 이름과 네임스페이스를 확인합니다. 현재 등록된 인스턴스는 DiscoverInstances로 따로 찾습니다. 작업자가 시작할 때 주소를 등록하고 소비자는 서비스 이름으로 조회합니다. 종료한 작업자의 주소가 계속 반환되지 않는지도 확인합니다. "
weight: 132
url: /resources/cloud-map.html
---

## 최소 구성 {#setup}

네임스페이스, 서비스 이름, 등록할 인스턴스와 주소 속성을 준비합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetService`에 서비스 ID를 넣어 이름과 네임스페이스를 확인합니다. 현재 등록된 인스턴스는 `DiscoverInstances`로 따로 찾습니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws servicediscovery list-services --query "Services[].Name"
```

## 응용과 연계 {#apply}

작업자가 시작할 때 주소를 등록하고 소비자는 서비스 이름으로 조회합니다. 종료한 작업자의 주소가 계속 반환되지 않는지도 확인합니다.

함께 읽기: [ECS]({{< relref "resources/ecs.md" >}}) · [Route53]({{< relref "resources/route53.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/cloudmap.md) — 공식 지원표 132번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetService` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/servicediscovery/get-service.html)
- [실제 기록 · 실습 42 · 고정 주소 대신 이름으로 사진 작업자 찾기]({{< relref "lab-42-service-discovery.md" >}})
