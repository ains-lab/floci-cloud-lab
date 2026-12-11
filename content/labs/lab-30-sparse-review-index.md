---
title: "실습 30 · 검수 대기 사진만 보이는 희소 인덱스 만들기"
description: "사진은 모두 원본 테이블에 두고 검수할 때만 인덱스 키를 붙입니다. 검수를 마친 사진이 목록에서는 사라져도 원본에는 남는지 봅니다."
weight: 30
url: /lab-30-sparse-review-index.html
---

사진은 모두 원본 테이블에 두고 검수할 때만 인덱스 키를 붙입니다. 검수를 마친 사진이 목록에서는 사라져도 원본에는 남는지 봅니다.

## 설계 선택과 호출 흐름 {#flow}

1. `CreateTable`에 사진 기본 키와 `reviewLane`을 파티션 키로 쓰는 GSI를 선언합니다. 대기 사진 두 장에만 `reviewLane`을 넣습니다.
2. 화면은 전체 테이블을 스캔하지 않고 `Query(IndexName=Review)`로 목록을 읽습니다.
3. 검수가 끝난 한 장에서 `UpdateItem REMOVE reviewLane`을 수행합니다. 목록의 변화와 원본 `GetItem` 결과를 따로 확인합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-indexes-general-sparse-indexes.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/30-sparse-review-index.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 30-sparse-review-index.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/30-sparse-review-index.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/30-sparse-review-index.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 11:39:45 KST] GET /_floci/health
RESULT: review index {cover,portrait} -> {portrait}; already-public absent in both
PASS: completed photo left review index but remained in base table
observed: ResourceNotFoundException
CLEAN: table and its review index absent
```

## 결과 읽기와 정리 {#cleanup}

인덱스가 갱신될 때까지 제한된 시간 동안 재조회합니다. 실습의 소요 시간은 실제 AWS의 인덱스 반영 SLA가 아닙니다. 작업 독점·공정성·테넌트별 분산까지 보장하는 작업 큐도 아닙니다.

**이해 확인:** 인덱스에서 사라진 사진은 삭제된 걸까요? 아니요. 원본 행은 유지되고 인덱스 키 속성만 없어집니다.

Floci 2.6.0 구현 문서: [dynamodb](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md)
