---
title: "Timestream for InfluxDB"
linkTitle: "데이터 · 공식표 063"
description: "센서 온도처럼 시각과 함께 계속 쌓이는 값을 저장할 때 측정값을 보낼 InfluxDB 주소를 찾습니다."
role: "data"
api: "GetDbInstance"
keywordsText: "데이터 실습용 서브넷·보안 그룹을 지정해 이름이 metrics-db인 InfluxDB 2.x 인스턴스 하나를 준비합니다. 조직은 lab, 측정값을 담을 버킷은 metrics로 정하고 생성 응답의 id를 보관합니다. GetDbInstance에 identifier로 metrics-db의 이름이 아닌 생성 때 받은 id를 넣습니다. status와 함께 endpoint, port를 읽습니다. port는 클라이언트에 지정할 외부 포트입니다. 온도 수집기의 InfluxDB 클라이언트에 그 주소와 포트, 조직 lab과 버킷 metrics를 설정합니다. 실제 엔진에서 센서 ID와 시각을 붙여 쓴 값을 다시 찾아봅니다. Docker가 없으면 AVAILABLE이어도 측정값을 받는 서버가 없을 수 있습니다. "
weight: 63
url: /resources/timestream-for-influxdb.html
---

## 최소 구성 {#setup}

실습용 서브넷·보안 그룹을 지정해 이름이 metrics-db인 InfluxDB 2.x 인스턴스 하나를 준비합니다. 조직은 lab, 측정값을 담을 버킷은 metrics로 정하고 생성 응답의 id를 보관합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetDbInstance`에 identifier로 metrics-db의 이름이 아닌 생성 때 받은 id를 넣습니다. status와 함께 endpoint, port를 읽습니다. port는 클라이언트에 지정할 외부 포트입니다.

## 응용과 연계 {#apply}

온도 수집기의 InfluxDB 클라이언트에 그 주소와 포트, 조직 lab과 버킷 metrics를 설정합니다. 실제 엔진에서 센서 ID와 시각을 붙여 쓴 값을 다시 찾아봅니다. Docker가 없으면 AVAILABLE이어도 측정값을 받는 서버가 없을 수 있습니다.

함께 읽기: [IoT Core]({{< relref "resources/iot-core.md" >}}) · [IoT Data]({{< relref "resources/iot-data.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/timestream-influxdb.md) — 공식 지원표 63번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetDbInstance` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/timestream-influxdb/get-db-instance.html)
