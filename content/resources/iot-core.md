---
title: "IoT Core"
linkTitle: "연결 · 공식표 147"
description: "실제 장치와 별개로 기기 이름과 속성을 등록해 관리할 때 씁니다."
role: "connect"
api: "CreateThing"
keywordsText: "연결 기기 이름과 속성(예: 설치 위치)을 정합니다. 레지스트리 등록과 통신용 인증·정책은 별도입니다. CreateThing에 고유 이름을 주고 반환된 thingArn을 보관합니다. DescribeThing으로 같은 이름과 속성을 다시 읽을 수 있습니다. 온도계의 등록 이름을 IoT Data 섀도 이름 경로에 사용합니다. 기기 레코드가 생겼다고 장치가 연결됐거나 측정값을 보냈다는 뜻은 아닙니다. "
weight: 147
url: /resources/iot-core.html
---

## 최소 구성 {#setup}

기기 이름과 속성(예: 설치 위치)을 정합니다. 레지스트리 등록과 통신용 인증·정책은 별도입니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`CreateThing`에 고유 이름을 주고 반환된 `thingArn`을 보관합니다. `DescribeThing`으로 같은 이름과 속성을 다시 읽을 수 있습니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws iot list-things --query "things[].thingName"
```

## 응용과 연계 {#apply}

온도계의 등록 이름을 IoT Data 섀도 이름 경로에 사용합니다. 기기 레코드가 생겼다고 장치가 연결됐거나 측정값을 보냈다는 뜻은 아닙니다.

함께 읽기: [IoT Data]({{< relref "resources/iot-data.md" >}}) · [Timestream for InfluxDB]({{< relref "resources/timestream-for-influxdb.md" >}}) · [EventBridge]({{< relref "resources/eventbridge.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/iot.md) — 공식 지원표 147번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `CreateThing` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/iot/create-thing.html)
