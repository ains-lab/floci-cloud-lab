---
title: "실습 71 · CloudFront 캐시 키에서 추적값만 제외하기"
description: "공개 상품 설명은 언어에 따라 다르지만 광고 추적값에는 영향을 받지 않습니다. 두 캐시 정책이 어떤 쿼리 값을 구별하는지 읽습니다."
weight: 71
url: /lab-71-cdn-cache-key.html
---

공개 상품 설명은 언어에 따라 다르지만 광고 추적값에는 영향을 받지 않습니다. 두 캐시 정책이 어떤 쿼리 값을 구별하는지 읽습니다.

## 설계 선택과 호출 흐름 {#flow}

**SAA-C03 3.4 · 자체 연습문제**

응답은 lang에 따라 번역되지만 campaign ID·쿠키·사용자 정보에는 달라지지 않습니다. 언어는 섞지 않으면서 같은 콘텐츠의 캐시 분할을 줄일 구성은? (하나 선택)

- A. 쿼리 문자열 전체를 키에 포함한다.
- B. lang만 캐시 키에 포함한다.
- C. 모든 쿼리 문자열을 키에서 제외한다.
- D. 모든 쿠키를 키에 넣고 언어는 제외한다.

**정답: B.** A는 캠페인마다 키를 나눕니다. C와 D는 언어별 응답을 구분하지 못합니다. 응답을 바꾸는 값만 남기는 것이 이 문제의 조건입니다.

**실행에서 볼 것:** 동일 TTL의 정책 두 개를 만들어 GetCachePolicy에서 쿼리 선택 방식과 이름 목록, 쿠키·헤더 제외를 읽습니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/71-cdn-cache-key.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 71-cdn-cache-key.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/71-cdn-cache-key.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/71-cdn-cache-key.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 22:09:31 KST] GET /_floci/health
observed: stored query key selector {'QueryStringBehavior': 'all'}
observed: stored query key selector {'QueryStringBehavior': 'whitelist', 'QueryStrings': {'Quantity': 1, 'Items': ['lang']}}
RESULT: all query parameters versus lang only, with unchanged default TTL 120
PASS: the second policy includes language but does not name campaign IDs in the cache key
observed: NoSuchCachePolicy
observed: NoSuchCachePolicy
CLEAN: both custom cache policies absent
```

## 결과 읽기와 정리 {#cleanup}

Floci는 실제 엣지 캐시가 아닙니다. 배포에 정책을 연결하거나 적중률·원본 부하·지연을 측정하지 않았습니다. 개인화된 응답에는 이 공개 페이지 정책을 그대로 적용하지 마세요.

**이해 확인:** 캠페인 값에 따라 실제 가격까지 달라진다면? 그 값을 빼도 된다는 전제가 깨집니다.

Floci 2.6.0 구현 문서: [cloudfront](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cloudfront.md)
