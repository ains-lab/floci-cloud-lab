---
title: "실습 46 · 같은 시각의 사진도 빠지지 않는 앨범 페이지 만들기"
description: "앨범별 파티션 키와 시각·사진 ID를 합친 정렬 키로 목록을 나눠 읽습니다. 첫 페이지 끝의 키가 다음 요청의 출발점입니다."
weight: 46
url: /lab-46-timeline-cursor.html
---

앨범별 파티션 키와 시각·사진 ID를 합친 정렬 키로 목록을 나눠 읽습니다. 첫 페이지 끝의 키가 다음 요청의 출발점입니다.

## 설계 선택과 호출 흐름 {#flow}

1. 두 앨범에 사진을 씁니다. A 앨범에는 같은 초에 저장된 서로 다른 사진을 넣습니다.
2. `Query`에 앨범 키와 `Limit=2`를 주고 최신순으로 읽습니다. 응답의 `LastEvaluatedKey`를 그대로 `ExclusiveStartKey`에 전달합니다.
3. 페이지를 합쳐 누락·중복·다른 앨범의 혼입을 검사합니다. 시각만 커서로 쓸 때와 달리 같은 초의 두 사진도 구별됩니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Query.Pagination.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/46-timeline-cursor.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 46-timeline-cursor.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/46-timeline-cursor.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/46-timeline-cursor.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 12:03:12 KST] GET /_floci/health
RESULT: page sizes 2,2,1; tied keys 10:00#c and 10:00#b both returned
PASS: five album A keys in descending order, no duplicates or album B keys
observed: ResourceNotFoundException
CLEAN: timeline table absent
```

## 결과 읽기와 정리 {#cleanup}

페이지를 읽는 도중 추가·삭제가 없는 고정 자료입니다. 다중 페이지에 대한 스냅샷 격리를 검증하지 않았으며, 키 범위 분리가 사용자 접근 권한을 대신하지 않습니다.

**이해 확인:** 시각만 같으면 같은 사진으로 처리해도 될까요? 아닙니다. 같은 파티션 안에서 정렬 키가 유일하려면 여기처럼 사진 ID도 포함해야 합니다.

Floci 2.6.0 구현 문서: [dynamodb](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md)
