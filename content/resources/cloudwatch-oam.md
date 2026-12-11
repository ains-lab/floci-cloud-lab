---
title: "CloudWatch OAM"
linkTitle: "관측·복구 · 공식표 037"
description: "여러 계정의 로그나 지표를 중앙 모니터링 계정에서 함께 보려 할 때 연결 관계를 관리합니다."
role: "observe"
api: "ListSinks"
keywordsText: "관측·복구 모니터링 계정에 수집 지점인 싱크를 만들고 정책을 정합니다. 원본 계정에서는 싱크로 연결되는 링크를 만듭니다. ListSinks로 현재 계정·리전의 Items에서 싱크 ARN을 고릅니다. 싱크만 만든 상태와 원본 링크가 연결된 상태는 다릅니다. CloudWatch Logs를 공유할 때 원본 링크의 자원 유형과 중앙 계정에서 조회 가능한 로그 그룹을 대조합니다. "
weight: 37
url: /resources/cloudwatch-oam.html
---

## 최소 구성 {#setup}

모니터링 계정에 수집 지점인 싱크를 만들고 정책을 정합니다. 원본 계정에서는 싱크로 연결되는 링크를 만듭니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListSinks`로 현재 계정·리전의 `Items`에서 싱크 ARN을 고릅니다. 싱크만 만든 상태와 원본 링크가 연결된 상태는 다릅니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws oam list-sinks
```

## 응용과 연계 {#apply}

CloudWatch Logs를 공유할 때 원본 링크의 자원 유형과 중앙 계정에서 조회 가능한 로그 그룹을 대조합니다.

함께 읽기: [CloudWatch Logs]({{< relref "resources/cloudwatch-logs.md" >}}) · [CloudWatch Metrics]({{< relref "resources/cloudwatch-metrics.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/oam.md) — 공식 지원표 37번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `ListSinks` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/oam/list-sinks.html)
