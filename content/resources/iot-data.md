---
title: "IoT Data"
linkTitle: "데이터 · 공식표 148"
description: "기기가 잠시 끊겨도 앱이 원하는 상태와 기기가 마지막으로 보고한 상태를 비교할 때 씁니다."
role: "data"
api: "GetThingShadow"
keywordsText: "데이터 기기 이름과 섀도 문서를 준비합니다. 앱이 바라는 값은 desired, 기기가 보고한 값은 reported에 둡니다. GetThingShadow에 기기 이름을 주고 응답 본문의 state와 version을 읽습니다. 두 값이 다르면 아직 반영되지 않은 변경입니다. 앱이 목표 온도를 바꾸면 장치는 적용 후 보고 값을 갱신합니다. 운영 화면은 두 값과 문서 버전을 사용해 명령 접수와 반영 완료를 구분합니다. "
weight: 148
url: /resources/iot-data.html
---

## 최소 구성 {#setup}

기기 이름과 섀도 문서를 준비합니다. 앱이 바라는 값은 `desired`, 기기가 보고한 값은 `reported`에 둡니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetThingShadow`에 기기 이름을 주고 응답 본문의 `state`와 `version`을 읽습니다. 두 값이 다르면 아직 반영되지 않은 변경입니다.

## 응용과 연계 {#apply}

앱이 목표 온도를 바꾸면 장치는 적용 후 보고 값을 갱신합니다. 운영 화면은 두 값과 문서 버전을 사용해 명령 접수와 반영 완료를 구분합니다.

함께 읽기: [Timestream for InfluxDB]({{< relref "resources/timestream-for-influxdb.md" >}}) · [IoT Core]({{< relref "resources/iot-core.md" >}}) · [EventBridge]({{< relref "resources/eventbridge.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/iot.md?plain=1#L238) — 공식 지원표 148번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetThingShadow` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/iot-data/get-thing-shadow.html)
- [실제 기록 · 실습 53 · IoT 섀도: 서버에서 바꾼 수집 주기를 장치도 적용했을까?]({{< relref "lab-53-iot-shadow.md" >}})
