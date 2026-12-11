---
title: "실습 61 · 같은 주문 세 건을 Query와 Scan으로 읽기"
description: "반환 행 수가 같아도 평가한 행 수가 달라질 수 있음을 같은 데이터로 확인합니다."
weight: 61
url: /lab-61-query-vs-scan.html
---

반환 행 수가 같아도 평가한 행 수가 달라질 수 있음을 같은 데이터로 확인합니다.

## 설계 선택과 호출 흐름 {#flow}

**SAA-C03 3.3 · 자체 연습문제**

DynamoDB는 고객을 파티션 키, 주문 번호를 정렬 키로 씁니다. 한 고객의 주문 전체를 가져오면서 불필요한 읽기를 피하려면? (하나 선택)

- A. 고객을 키 조건으로 Query한다.
- B. Scan한 뒤 고객으로 필터링한다.
- C. 같은 Scan에 ProjectionExpression만 추가한다.
- D. 고객 키만 넣어 GetItem을 한 번 호출한다.

**정답: A.** Query는 해당 키 범위로 대상을 좁힙니다. Scan의 필터와 반환 속성 선택은 읽은 뒤 적용되고, 복합 키의 GetItem은 정렬 키까지 지정한 한 항목만 읽습니다.

**실행에서 볼 것:** 고객 네 명에 세 행씩 넣고 같은 고객을 조회합니다. 실제 키 집합, Count, ScannedCount를 두 응답에서 비교합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-query-scan.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/61-query-vs-scan.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 61-query-vs-scan.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/61-query-vs-scan.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/61-query-vs-scan.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 21:54:07 KST] GET /_floci/health
observed: evaluated rows scan/query: 12 3
RESULT: same three C rows; evaluated 12 with Scan vs 3 with Query
PASS: applying the partition key before reading reduced the evaluated set
observed: ResourceNotFoundException
CLEAN: table absent
```

## 결과 읽기와 정리 {#cleanup}

한 페이지에 드는 작은 자료입니다. ScannedCount는 읽기 용량 단위(RCU), 밀리초, 청구액이 아닙니다. 큰 결과는 LastEvaluatedKey로 이어 읽어야 합니다.

**이해 확인:** 두 응답 모두 Count가 3이라면 효율도 같을까요? ScannedCount를 함께 읽어 보세요.

Floci 2.6.0 구현 문서: [dynamodb](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md)
