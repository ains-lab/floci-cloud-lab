---
title: "실습 41 · 오류와 지연이 함께 발생할 때만 경보 올리기"
description: "두 지표 신호를 AND로 묶습니다. 오류만 발생했을 때, 둘 다 발생했을 때, 한쪽이 해제된 뒤의 복합 경보 상태를 비교합니다."
weight: 41
url: /lab-41-composite-alarm.html
---

두 지표 신호를 AND로 묶습니다. 오류만 발생했을 때, 둘 다 발생했을 때, 한쪽이 해제된 뒤의 복합 경보 상태를 비교합니다.

## 설계 선택과 호출 흐름 {#flow}

1. 오류와 지연 경보를 만들고 `PutCompositeAlarm`으로 두 자식 상태의 AND 조건을 설정합니다.
2. 지표 측정과 조건 평가를 분리하기 위해 `SetAlarmState`로 자식 상태만 조작합니다. 부모 경보의 상태는 직접 바꾸지 않습니다.
3. 각 단계의 부모 상태를 `DescribeAlarms(AlarmTypes=[CompositeAlarm])`로 읽고 `OK → ALARM → OK`를 확인합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Create_Composite_Alarm.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/41-composite-alarm.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 41-composite-alarm.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/41-composite-alarm.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/41-composite-alarm.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 11:54:30 KST] GET /_floci/health
RESULT: errors only=OK; errors and latency=ALARM; latency only=OK
PASS: composite followed both child states without setting parent directly
CLEAN: composite and both child alarms absent
```

## 결과 읽기와 정리 {#cleanup}

복합 조건의 진리표를 검증했으며 오류 트래픽을 만들거나 알림을 실제 당직자에게 보내지 않았습니다. 지표에서 수신 큐까지 전달되는 경로는 19번에서 확인할 수 있습니다.

**이해 확인:** 둘 중 하나만 위험해도 호출해야 한다면 이 규칙이 맞을까요? 아닙니다. 그 경우 OR 규칙 또는 독립 경보가 필요합니다.

Floci 2.6.0 구현 문서: [cloudwatch](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cloudwatch.md)
