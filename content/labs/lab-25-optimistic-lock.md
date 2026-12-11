---
title: "실습 25 · 두 편집자가 같은 사진을 수정할 때 덮어쓰기 막기"
description: "두 편집자가 모두 1판을 열었을 때 먼저 저장한 제목이 나중 요청 때문에 사라지지 않게 합니다. 오래된 쓰기가 거부된 뒤 재조회와 병합을 비교합니다."
weight: 25
url: /lab-25-optimistic-lock.html
---

두 편집자가 모두 1판을 열었을 때 먼저 저장한 제목이 나중 요청 때문에 사라지지 않게 합니다. 오래된 쓰기가 거부된 뒤 재조회와 병합을 비교합니다.

## 설계 선택과 호출 흐름 {#flow}

1. 두 편집자가 `GetItem(ConsistentRead=True)`로 같은 버전을 엽니다.
2. A는 `UpdateItem`에서 읽었던 개정 번호를 조건으로 제목을 저장합니다. B가 예전 번호로 다른 변경을 보내면 조건이 맞지 않아 거부됩니다.
3. B는 충돌을 사용자에게 표시할 수 있습니다. 여기서는 서로 다른 필드라서 최신 항목을 읽고 색상만 다시 적용합니다. 두 변경이 최종 항목에 남아야 합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BestPractices_ImplementingVersionControl.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/25-optimistic-lock.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 25-optimistic-lock.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/25-optimistic-lock.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/25-optimistic-lock.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 11:33:40 KST] GET /_floci/health
observed: ConditionalCheckFailedException
RESULT: stale edit rejected; revision 2 still has sunrise and gray
PASS: re-read and merge preserved both independent edits at revision 3
observed: ResourceNotFoundException
CLEAN: table absent
```

## 결과 읽기와 정리 {#cleanup}

동시 프로세스의 속도 경쟁을 재지 않고 두 요청이 같은 버전을 읽는 순서를 고정했습니다. 같은 필드의 수정까지 자동으로 병합하는 규칙이나 분산 잠금을 검증한 것은 아닙니다.

**이해 확인:** 충돌 응답을 받은 요청을 그대로 재시도하면 될까요? 예전 버전이므로 다시 거부됩니다. 최신 버전을 읽고 변경을 적용해도 되는지 판단해야 합니다.

Floci 2.6.0 구현 문서: [dynamodb](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md)
