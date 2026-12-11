---
title: "실습 26 · 미리보기 작업을 일괄 내보내기 적체에서 분리하기"
description: "느린 내보내기 요청이 밀려도 미리보기 전용 작업자가 자기 큐에서 일을 끝낼 수 있도록 통로를 둘로 나눕니다."
weight: 26
url: /lab-26-worker-bulkhead.html
---

느린 내보내기 요청이 밀려도 미리보기 전용 작업자가 자기 큐에서 일을 끝낼 수 있도록 통로를 둘로 나눕니다.

## 설계 선택과 호출 흐름 {#flow}

1. 라우터가 내보내기 요청 세 건은 일괄 처리 큐, 미리보기 한 건은 전용 큐로 보냅니다.
2. 내보내기 소비자는 실행하지 않고 미리보기 소비자만 `ReceiveMessage`와 `DeleteMessage`를 호출합니다.
3. 느린 쪽을 나중에 열어 원래 세 작업 ID를 대조합니다. 큐가 비었다는 추측이나 근사 카운트에 의존하지 않습니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_fault_isolation_use_bulkhead.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/26-worker-bulkhead.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 26-worker-bulkhead.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/26-worker-bulkhead.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/26-worker-bulkhead.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 11:34:26 KST] GET /_floci/health
RESULT: preview-1 acknowledged before starting the export consumer
PASS: all three export jobs remained available on the other lane
CLEAN: both queues absent
```

## 결과 읽기와 정리 {#cleanup}

큐와 소비 경로를 분리한 최소 격리 사례입니다. 전용 워커 CPU·계정별 할당량·리전 장애 격리나 응답시간 SLA를 입증하지 않았습니다.

**이해 확인:** 큐만 두 개 만들고 같은 워커 풀이 일괄 처리에 모든 슬롯을 쓴다면 충분할까요? 아닙니다. 운영에서는 소비 능력과 공유 의존성도 분리해야 합니다.

Floci 2.6.0 구현 문서: [sqs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md)
