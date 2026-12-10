---
title: "실습 19 · 오류 로그 한 줄이 당직 알림까지 도착했을까?"
description: "작업자는 INFO와 ERROR 로그만 씁니다. 오류 지표가 1이 된 것과 CloudWatch 경보가 SNS를 거쳐 당직 수신 큐에 도착한 것을 각각 확인합니다."
weight: 19
url: /lab-19-oncall-alarm.html
---

작업자는 INFO와 ERROR 로그만 씁니다. 오류 지표가 1이 된 것과 CloudWatch 경보가 SNS를 거쳐 당직 수신 큐에 도착한 것을 각각 확인합니다.

## 어떤 API를 왜 연결할까? {#flow}

**당직자의 질문:** 애플리케이션에서 오류가 났는데 호출이 오지 않았습니다. 필터가 로그를 놓친 것인지, 경보가 아직 평가되지 않았는지, 알림 전달이 끊긴 것인지 어떻게 나눠 볼까요?

| 확인 위치 | 설정 또는 API | 이번 성공 기준 |
|---|---|---|
| 로그 → 지표 | `PutMetricFilter` 후 `PutLogEvents`에 INFO·ERROR 한 줄씩 | `GetMetricStatistics`: `Sum=1`, `SampleCount=1` |
| 지표 → 경보 | `PutMetricAlarm`: 60초 합계가 1 이상인 구간 하나 | 사람이 `SetAlarmState`를 호출하지 않아도 경보 상태 전환 |
| 경보 → 당직 채널 | `AlarmActions`의 SNS 토픽 → SQS 구독 | `ReceiveMessage` 안의 토픽·경보 이름과 `NewStateValue=ALARM` 일치 |

완료된 평가 구간을 재현하기 위해 합성 로그의 발생 시각은 Floci HTTP 응답의 `Date`를 기준으로 **직전 분**에 둡니다. 원본 기록의 KST는 호출을 보낸 시각이며, 합성 이벤트의 발생 시각과 다릅니다.

**운영 참고:** [AWS 설명 · 지표 경보와 상태 전환 알림](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/19-oncall-alarm.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 19-oncall-alarm.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/19-oncall-alarm.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/19-oncall-alarm.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 06:10:51 KST] GET /_floci/health
[2026-12-11 06:10:51 KST] put_log_events {"logGroupName": "/lab/gallery/photo-8003167df7ae", "logStreamName": "worker", "logEvents": [{"timestamp": 1796936865000, "message": "{\"level\": \"INFO\", \"job\": \"photo-8003167df7ae\"}"}, {"timestamp": 1796936865000, "message": "{\"level\": \"ERROR\", \"job\": \"photo-8003167df7ae\"}"}]}
[2026-12-11 06:11:00 KST] get_metric_statistics {"Namespace": "Lab/Gallery/photo-8003167df7ae", "MetricName": "ThumbnailErrors", "StartTime": "2026-12-10 21:06:50+00:00", "EndTime": "2026-12-10 21:10:50+00:00", "Period": 60, "Statistics": ["Sum", "SampleCount"]}
RESULT: input INFO + ERROR; metric Sum=1, SampleCount=1
RESULT: SNS notification in SQS: matching topic and alarm; NewStateValue=ALARM
PASS: application only wrote logs; matching metric and downstream alert observed
observed: NotFound
CLEAN: alarm, group, topic and queue absent; metric sample subject to retention
```

## 결과 읽기와 정리 {#cleanup}

첫 시도에서는 지표 1이 조회됐지만 관찰 시간 안에 알림이 오지 않았습니다. 클라이언트 시계가 Floci의 HTTP 시각보다 약 2분 앞서 있었습니다. 게재한 실행에서는 완료된 구간에 입력을 넣어 실제 SNS 알림을 수신했습니다. 따라서 이 실습으로 운영 경보의 지연 시간을 추정하면 안 됩니다. 당직 채널은 외부 메일·문자 대신 로컬 큐입니다. 필터·로그 그룹·경보·토픽·큐는 삭제했으며, 이미 기록된 사용자 지표 표본은 보존 대상입니다.

**이해 확인:** 경보가 설정돼 있다는 것만으로 당직 알림 테스트에 합격할 수 있을까요? 수신 큐에서 같은 경보 이름과 전환 상태를 확인해야 합니다.

Floci 2.6.0 구현 문서: [CloudWatch Logs·경보](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cloudwatch.md) · [SNS](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sns.md) · [SQS](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md)
