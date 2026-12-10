---
title: "실습 8 · 사진 설정을 읽고 요청 ID로 로그 찾기"
linkTitle: "실습 8 · 사진 설정을 읽고 요청 ID로 로그 찾기"
description: Parameter Store에 저장한 너비를 다시 읽고, 두 로그 중 이 요청의 기록만 찾습니다.
weight: 8
url: /lab-08-settings-logs.html
---

Parameter Store에 저장한 너비를 다시 읽고, 두 로그 중 이 요청의 기록만 찾습니다.

## 무엇을 비교하나? {#flow}

1. 고유한 경로의 문자열 파라미터에 `320`을 넣고 다시 읽습니다.
2. 읽은 값을 사진 요청 로그에 넣고 다른 요청의 로그도 같은 스트림에 씁니다. 파라미터와 로그 사이의 연결은 이 스크립트가 담당합니다.
3. 현재 요청 ID로 로그를 필터링해 결과가 딱 한 건이고 그 안의 너비가 읽었던 값인지 확인합니다.

## 직접 따라 하기 {#run}

터미널 A에서 [기존 Floci 연결 방법]({{< relref "install.md#connect" >}})대로 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 스크립트는 `127.0.0.1:4566`의 Floci 2.6.0인지 확인한 뒤 실행하며 실제 AWS 키는 필요 없습니다. [공통 연결 파일](labs/series/floci_lab.py)과 [이번 실습 코드](labs/series/08-settings-logs.py)를 같은 폴더에 각각 `floci_lab.py`와 `08-settings-logs.py`로 저장합니다. Python 3의 가상환경에서 다음과 같이 실행하세요. 격리 환경이라면 SDK를 먼저 준비합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 08-settings-logs.py
```

## 실습에 사용한 스크립트 {#scripts}

첫 번째 파일은 직접 실행하는 코드이고, `floci_lab.py`는 옆에 두고 불러오는 공통 파일입니다. 파일명을 펼치면 전체 코드를 볼 수 있습니다.

{{< lab-script "series/08-settings-logs.py" "이번 실습의 실행·검증 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 연결과 호출 시각 기록에 쓰는 공통 코드" >}}

## 실제 호출과 결과 {#result}

다음은 같은 실행에서 기록한 한국 시각(KST), SDK 메서드·인자, 확인한 값입니다. 매번 새 실습 이름을 쓰므로 그대로 입력할 필요는 없습니다. [전체 실행 기록](labs/series/08-settings-logs.txt)

```text
[2026-12-11 05:25:32 KST] GET /_floci/health
Floci 2.6.0 UP; lab = photo-7e2626a19180
[2026-12-11 05:25:33 KST] put_parameter {"Name": "/lab/photos/photo-7e2626a19180/max-width", "Type": "String", "Value": "320", "Overwrite": false}
[2026-12-11 05:25:33 KST] get_parameter {"Name": "/lab/photos/photo-7e2626a19180/max-width"}
parameter width: 320
[2026-12-11 05:25:33 KST] create_log_group {"logGroupName": "/lab/photos/photo-7e2626a19180"}
[2026-12-11 05:25:33 KST] create_log_stream {"logGroupName": "/lab/photos/photo-7e2626a19180", "logStreamName": "worker"}
[2026-12-11 05:25:33 KST] put_log_events {"logGroupName": "/lab/photos/photo-7e2626a19180", "logStreamName": "worker", "logEvents": [{"timestamp": 1796934333122, "message": "{\"requestId\": \"other\", \"width\": 64}"}, {"timestamp": 1796934333123, "message": "{\"requestId\": \"photo-7e2626a19180\", \"width\": 320}"}]}
[2026-12-11 05:25:33 KST] filter_log_events {"logGroupName": "/lab/photos/photo-7e2626a19180"}
[2026-12-11 05:25:33 KST] filter_log_events {"logGroupName": "/lab/photos/photo-7e2626a19180", "filterPattern": "\"photo-7e2626a19180\""}
filtered: [{'requestId': 'photo-7e2626a19180', 'width': 320}]
PASS: two events stored; one matching request with width 320
[2026-12-11 05:25:33 KST] delete_log_group {"logGroupName": "/lab/photos/photo-7e2626a19180"}
[2026-12-11 05:25:33 KST] delete_parameter {"Name": "/lab/photos/photo-7e2626a19180/max-width"}
[2026-12-11 05:25:33 KST] get_parameter {"Name": "/lab/photos/photo-7e2626a19180/max-width"}
observed: ParameterNotFound
[2026-12-11 05:25:33 KST] describe_log_groups {"logGroupNamePrefix": "/lab/photos/photo-7e2626a19180"}
CLEAN: parameter and log group absent
```

## 정리와 해석 {#cleanup}

CloudWatch가 앱의 로그를 자동 수집한 것이 아닙니다. 요청 ID를 넣어 직접 쓴 로그에서 다른 요청이 걸러지는지를 확인합니다. `PASS`는 위 비교를 통과한 시점, `CLEAN`은 정리 확인 또는 읽기 전용 실습 종료 시점입니다.

Floci 2.6.0 구현 문서: [ssm](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ssm.md) · [cloudwatch](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cloudwatch.md)
