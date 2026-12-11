---
title: "실습 68 · Athena 쿼리 한 건의 스캔 상한 설정하기"
description: "작업 그룹 전체의 일일 경보와 쿼리 한 건의 스캔 상한을 구별합니다."
weight: 68
url: /lab-68-athena-scan-cap.html
---

작업 그룹 전체의 일일 경보와 쿼리 한 건의 스캔 상한을 구별합니다.

## 설계 선택과 호출 흐름 {#flow}

**SAA-C03 4.3 · 자체 연습문제**

분석가의 실수로 한 쿼리가 큰 테이블을 끝까지 읽지 않게 하고 싶습니다. 한도 초과 알림만 받는 것으로는 부족합니다. 무엇을 설정해야 할까요? (하나 선택)

- A. 그룹의 하루 스캔량에 경보를 둔다.
- B. 결과 버킷을 압축한다.
- C. 작업 그룹의 쿼리당 스캔 한도를 지정한다.
- D. 일일 예산 알림만 설정한다.

**정답: C.** AWS의 쿼리당 한도는 초과 쿼리 취소를 위한 설정입니다. 누적 경보와 예산 알림은 같은 동작이 아니며, 결과 저장 방식은 원본 스캔량을 제한하지 않습니다.

**실행에서 볼 것:** 빈 작업 그룹과 20 MiB 상한을 둔 그룹을 각각 조회해서 같은 필드가 없는 경우와 20971520인 경우를 대조합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/athena/latest/ug/workgroups-setting-control-limits-cloudwatch.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/68-athena-scan-cap.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 68-athena-scan-cap.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/68-athena-scan-cap.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/68-athena-scan-cap.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 22:06:25 KST] GET /_floci/health
RESULT: per-query byte ceilings, baseline vs limited workgroup: [None, 20971520]
PASS: only the limited workgroup stores a 20 MiB per-query cutoff
observed: InvalidRequestException
observed: InvalidRequestException
CLEAN: both workgroups absent
```

## 결과 읽기와 정리 {#cleanup}

작업 그룹 설정만 검증했습니다. 대용량 쿼리를 제출하거나 취소 상태·청구액을 측정하지 않았습니다. 상한은 이미 수행한 스캔을 무료로 만들지 않습니다.

**이해 확인:** 하루 총 스캔량만 감시하면 단일 쿼리가 자동 중단될까요? 두 제어의 단위와 동작을 구별하세요.

Floci 2.6.0 구현 문서: [athena](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/athena.md)
