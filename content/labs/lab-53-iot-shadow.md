---
title: "실습 53 · IoT 섀도: 서버에서 바꾼 수집 주기를 장치도 적용했을까?"
description: "센서가 마지막으로 보고한 주기는 60초입니다. 운영자가 15초로 바꾼 직후와 장치가 다시 보고한 뒤의 섀도 문서를 나란히 읽습니다."
weight: 53
url: /lab-53-iot-shadow.html
---

센서가 마지막으로 보고한 주기는 60초입니다. 운영자가 15초로 바꾼 직후와 장치가 다시 보고한 뒤의 섀도 문서를 나란히 읽습니다.

## 설계 선택과 호출 흐름 {#flow}

**선택 기준:** 장치가 늘 연결되어 있지 않고 최신 설정 하나가 중요하면, 연결 중에만 받을 수 있는 명령 대신 장치 섀도에 목표를 남깁니다. 반대로 버튼을 누른 횟수처럼 모든 사건이 중요하다면 최신 상태 하나로 이력을 대신할 수 없습니다.

1. 모의 센서가 `reported.sampleSeconds=60`을 기록합니다. 운영자는 `desired.sampleSeconds=15`만 씁니다.
2. 장치가 응답하기 전에 `GetThingShadow`로 다시 읽습니다. 목표는 15, 보고값은 60이고 `delta`에는 15가 있어야 합니다.
3. 모의 센서가 조회한 차이를 읽어 15를 보고합니다. 두 번째 조회에서 목표와 보고값이 같고 `delta`가 없거나 비었는지 확인합니다.

**질문의 출처:** [Chris Adamson이 LinkedIn에 소개한 IoT Core 구성](https://www.linkedin.com/posts/chrisadamson_getting-started-with-aws-iot-core-for-smart-activity-7373330878862782464-aQ12)은 장치 상태 동기화에 섀도를 씁니다. 아래 AWS 문서에서 `desired`, `reported`, `delta`의 의미를 대조했습니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/iot/latest/developerguide/device-shadow-document.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/53-iot-shadow.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 53-iot-shadow.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/53-iot-shadow.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/53-iot-shadow.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 13:20:15 KST] GET /_floci/health
observed: version 2 state {"delta": {"sampleSeconds": 15}, "desired": {"sampleSeconds": 15}, "reported": {"sampleSeconds": 60}}
observed: version 3 state {"desired": {"sampleSeconds": 15}, "reported": {"sampleSeconds": 15}}
RESULT: cloud requested 15 s while device still reported 60 s; after report both are 15 s
PASS: delta present before the simulated device report and absent or empty after it
observed: ResourceNotFoundException
observed: ResourceNotFoundException
CLEAN: shadow and thing absent
```

## 결과 읽기와 정리 {#cleanup}

확인한 것은 Floci 섀도에 기록된 값입니다. 두 역할은 같은 스크립트에서 순서대로 호출했습니다. 실제 센서를 분리했다가 재연결하거나 MQTT·인증서·펌웨어·물리 장치의 수집 주기를 시험한 것은 아닙니다.

**이해 확인:** 첫 번째 조회에서 대시보드에 ‘15초 적용 완료’라고 표시해도 될까요? 아니요. 15초는 목표이고, 장치의 마지막 보고는 아직 60초입니다.

Floci 2.6.0 구현 문서: [iot](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/iot.md)
