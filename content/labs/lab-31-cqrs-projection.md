---
title: "실습 31 · 앨범의 쓰기 기록과 조회용 집계 분리하기"
description: "사진 추가·제거는 이벤트 행으로 남기고 조회 화면은 별도 집계 행 하나만 읽습니다. 반영 전의 낡은 값과 원본으로 재구축한 값을 비교합니다."
weight: 31
url: /lab-31-cqrs-projection.html
---

사진 추가·제거는 이벤트 행으로 남기고 조회 화면은 별도 집계 행 하나만 읽습니다. 반영 전의 낡은 값과 원본으로 재구축한 값을 비교합니다.

## 설계 선택과 호출 흐름 {#flow}

1. 쓰기 모델은 이벤트마다 고유 키를 붙여 `PutItem`합니다. 조건부 저장으로 같은 키의 덮어쓰기를 막습니다.
2. 투영 작업자는 이벤트를 순번대로 적용해 사진 집합을 구하고, 조회 모델에는 목록과 개수만 저장합니다. 다음 명령 뒤에 작업자를 기다리면 조회 모델은 직전 값입니다.
3. 집계 행을 지우고 원본 기록에서 다시 만들었을 때도 같은 최종 상태여야 합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/prescriptive-guidance/latest/modernization-data-persistence/cqrs-pattern.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/31-cqrs-projection.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 31-cqrs-projection.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/31-cqrs-projection.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/31-cqrs-projection.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 11:40:42 KST] GET /_floci/health
RESULT: read model stayed at 2 before projection; rebuilding produced portrait only
PASS: erased summary rebuilt from three immutable event rows with count=1
observed: ResourceNotFoundException
CLEAN: events and view table absent
```

## 결과 읽기와 정리 {#cleanup}

두 모델은 같은 실습 테이블의 서로 다른 키입니다. 투영 작업은 수동 호출하고 고정된 세 이벤트만 처리합니다. 이벤트 스트림, 대규모 스캔, 지연 시간이나 원자적 다중 모델 갱신을 측정하지 않았습니다.

**이해 확인:** 읽기 모델을 지웠는데 쓰기 모델까지 잃었을까요? 아닙니다. 이 실습의 원본은 이벤트이므로 같은 순서로 적용하면 집계를 다시 만들 수 있습니다.

Floci 2.6.0 구현 문서: [dynamodb](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md)
