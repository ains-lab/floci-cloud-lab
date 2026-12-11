---
title: "실습 60 · 오래된 보고서만 저비용 스토리지로 옮기는 규칙"
description: "보관 경로와 운영 경로가 섞인 버킷에서 전환 대상과 현재 저장 클래스를 구별합니다."
weight: 60
url: /lab-60-s3-lifecycle-tiers.html
---

보관 경로와 운영 경로가 섞인 버킷에서 전환 대상과 현재 저장 클래스를 구별합니다.

## 설계 선택과 호출 흐름 {#flow}

**SAA-C03 4.1 · 자체 연습문제**

256 KiB 이상 보고서를 처음 30일은 자주 읽고, 이후에는 드물지만 즉시 읽습니다. 365일 이후에는 복원을 기다릴 수 있습니다. 운영 파일은 그대로 두고 별도 스케줄러를 관리하지 않으려면? (하나 선택)

- A. 버킷 전체를 즉시 Glacier Flexible Retrieval로 복사한다.
- B. 객체 만료를 30일로 설정한다.
- C. archive/에만 30일 Standard-IA, 365일 Glacier Flexible Retrieval 전환 규칙을 둔다.
- D. 운영 파일까지 매일 목록을 조회해 직접 복사한다.

**정답: C.** 접두사가 대상을, 전환 일수와 클래스가 시점별 조회 요구를 구분합니다. A는 즉시 조회 조건과 범위를 어기고 B는 삭제입니다. D는 불필요한 작업을 운영해야 합니다.

**실행에서 볼 것:** 규칙이 없을 때와 있을 때의 API 응답, 접두사로 조회한 키, 두 객체의 현재 클래스를 비교합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AmazonS3/latest/userguide/intro-lifecycle-rules.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/60-s3-lifecycle-tiers.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 60-s3-lifecycle-tiers.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/60-s3-lifecycle-tiers.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/60-s3-lifecycle-tiers.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 21:53:06 KST] GET /_floci/health
observed: putting 262144 synthetic bytes at archive/report
observed: putting 262144 synthetic bytes at live/report
observed: NoSuchLifecycleConfiguration
RESULT: prefix selects ['archive/report'] ; stored transitions [{'Days': 30, 'StorageClass': 'STANDARD_IA'}, {'Days': 365, 'StorageClass': 'GLACIER'}] ; current classes ['STANDARD', 'STANDARD']
PASS: rule saved for archive/ only; neither new object transitioned at configuration time
observed: 404
CLEAN: objects removed and bucket absent
```

## 결과 읽기와 정리 {#cleanup}

30일이나 365일이 경과하지 않았습니다. 실제 전환·복원 지연·요금은 미검증입니다. 운영 비용은 객체 크기와 수, 최소 보관 기간, 전환 요청·조회량까지 비교하세요.

**이해 확인:** 규칙 생성 직후 HeadObject의 클래스는 무엇이어야 할까요? 미래의 전환 설정과 오늘의 저장 위치는 다릅니다.

Floci 2.6.0 구현 문서: [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md)
