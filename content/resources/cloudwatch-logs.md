---
title: "CloudWatch Logs"
linkTitle: "관측·복구 · 공식표 039"
description: "주문 한 건이 어디서 멈췄는지 찾을 때 앱이 시간순으로 남긴 메시지를 읽습니다."
role: "observe"
api: "GetLogEvents"
keywordsText: "관측·복구 로그 그룹 /demo/orders 아래에 스트림 worker-1을 만들고, 현재 시각과 메시지 order-17 accepted를 담은 이벤트 한 건을 기록합니다. GetLogEvents에 logGroupName=/demo/orders와 logStreamName=worker-1을 넣습니다. events의 message에서 주문 번호를 찾고 timestamp로 기록 시각을 확인합니다. 주문 처리 Lambda가 요청 ID를 로그 메시지에 함께 남기도록 합니다. 문의가 오면 해당 스트림에서 같은 ID의 마지막 메시지를 찾아 어느 처리 단계까지 갔는지 확인합니다. "
weight: 39
url: /resources/cloudwatch-logs.html
---

## 최소 구성 {#setup}

로그 그룹 /demo/orders 아래에 스트림 worker-1을 만들고, 현재 시각과 메시지 order-17 accepted를 담은 이벤트 한 건을 기록합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetLogEvents`에 logGroupName=/demo/orders와 logStreamName=worker-1을 넣습니다. events의 message에서 주문 번호를 찾고 timestamp로 기록 시각을 확인합니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws logs describe-log-groups --log-group-name-prefix /demo/
```

## 응용과 연계 {#apply}

주문 처리 Lambda가 요청 ID를 로그 메시지에 함께 남기도록 합니다. 문의가 오면 해당 스트림에서 같은 ID의 마지막 메시지를 찾아 어느 처리 단계까지 갔는지 확인합니다.

함께 읽기: [Lambda]({{< relref "resources/lambda.md" >}}) · [CloudWatch OAM]({{< relref "resources/cloudwatch-oam.md" >}}) · [CloudWatch Metrics]({{< relref "resources/cloudwatch-metrics.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/cloudwatch.md) — 공식 지원표 39번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetLogEvents` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/logs/get-log-events.html)
- [실제 기록 · 실습 8 · 사진 설정을 읽고 요청 ID로 로그 찾기]({{< relref "lab-08-settings-logs.md" >}})
- [실제 기록 · 실습 19 · 오류 로그 한 줄이 당직 알림까지 도착했을까?]({{< relref "lab-19-oncall-alarm.md" >}})
