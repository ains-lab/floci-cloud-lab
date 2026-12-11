---
title: "CloudWatch Metrics"
linkTitle: "관측·복구 · 공식표 040"
description: "시간대별 요청 건수를 비교할 때 앱이 기록한 숫자를 일정한 간격으로 더해 봅니다."
role: "observe"
api: "GetMetricStatistics"
keywordsText: "관측·복구 MyApp이라는 지표 묶음에 RequestCount를 만들려면 Service=api, 단위 Count, 값 1인 표본을 현재 시각으로 한 건 기록합니다. GetMetricStatistics에 Namespace=MyApp, MetricName=RequestCount, 같은 Service 차원, 표본 시각 전후 5분을 StartTime과 EndTime으로 지정합니다. Period=300과 Statistics=[Sum]을 쓰면 Datapoints의 Sum은 각 5분 구간에 기록한 값의 합입니다. 주문 API는 요청마다 값 1을 보냅니다. CloudWatch 대시보드에서도 같은 Service와 5분 합계를 선택해야 여러 서비스의 요청 수를 혼동하지 않습니다. 지표 메트릭"
weight: 40
url: /resources/cloudwatch-metrics.html
---

## 최소 구성 {#setup}

MyApp이라는 지표 묶음에 RequestCount를 만들려면 Service=api, 단위 Count, 값 1인 표본을 현재 시각으로 한 건 기록합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetMetricStatistics`에 Namespace=MyApp, MetricName=RequestCount, 같은 Service 차원, 표본 시각 전후 5분을 StartTime과 EndTime으로 지정합니다. Period=300과 Statistics=[Sum]을 쓰면 Datapoints의 Sum은 각 5분 구간에 기록한 값의 합입니다.

## 응용과 연계 {#apply}

주문 API는 요청마다 값 1을 보냅니다. CloudWatch 대시보드에서도 같은 Service와 5분 합계를 선택해야 여러 서비스의 요청 수를 혼동하지 않습니다.

함께 읽기: [CloudWatch OAM]({{< relref "resources/cloudwatch-oam.md" >}}) · [CloudWatch Logs]({{< relref "resources/cloudwatch-logs.md" >}}) · [Managed Prometheus (AMP)]({{< relref "resources/managed-prometheus-amp.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/cloudwatch.md?plain=1#L439) — 공식 지원표 40번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetMetricStatistics` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/cloudwatch/get-metric-statistics.html)
- [실제 기록 · 실습 19 · 오류 로그 한 줄이 당직 알림까지 도착했을까?]({{< relref "lab-19-oncall-alarm.md" >}})
- [실제 기록 · 실습 41 · 오류와 지연이 함께 발생할 때만 경보 올리기]({{< relref "lab-41-composite-alarm.md" >}})
