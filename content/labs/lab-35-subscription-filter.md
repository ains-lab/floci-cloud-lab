---
title: "실습 35 · 본문은 같은데 검토 큐에는 왜 한 건만 올까?"
description: "사진 한 장의 본문은 그대로 두고 SNS 메시지 속성만 바꿉니다. 필터가 없는 감사 큐와 ready만 받는 검토 큐에서 같은 발행을 추적합니다."
weight: 35
url: /lab-35-subscription-filter.html
---

사진 한 장의 본문은 그대로 두고 SNS 메시지 속성만 바꿉니다. 필터가 없는 감사 큐와 ready만 받는 검토 큐에서 같은 발행을 추적합니다.

## 설계 선택과 호출 흐름 {#flow}

1. `CreateTopic`, `CreateQueue`, `Subscribe`로 한 주제에 두 SQS 구독을 연결합니다. `audit`에는 필터를 두지 않고 `review`에만 `FilterPolicyScope=MessageAttributes`와 `FilterPolicy={"stage":["ready"]}`를 줍니다.
2. `Publish`를 두 번 호출합니다. 두 본문 모두 같은 `photoId`와 `stage=draft`를 담습니다. `MessageAttributes.stage.StringValue`만 `draft`에서 `ready`로 바꾸고 각각의 발행 ID를 기억합니다.
3. `ReceiveMessage`로 각 큐의 SNS 봉투를 열어 `TopicArn`, `Message`, `MessageId`를 대조합니다. `audit`에는 두 발행, `review`에는 `ready` 발행만 있어야 합니다. `DeleteMessage` 후 한 번 더 읽어 예상 밖의 전달도 검사합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/sns/latest/dg/sns-subscription-filter-policies.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/35-subscription-filter.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 35-subscription-filter.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/35-subscription-filter.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/35-subscription-filter.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 12:08:53 KST] GET /_floci/health
observed: published MessageId=6651670c-a1ef-4f68-ad10-dee952b0262e stage=draft
observed: published MessageId=dd5ab817-fd3c-49b5-8b57-db916dfdba31 stage=ready
observed: audit received SNS MessageId=6651670c-a1ef-4f68-ad10-dee952b0262e
observed: audit received SNS MessageId=dd5ab817-fd3c-49b5-8b57-db916dfdba31
RESULT: audit 큐의 MessageId와 일치한 발행=['draft', 'ready']; 본문의 stage=draft
observed: review received SNS MessageId=dd5ab817-fd3c-49b5-8b57-db916dfdba31
RESULT: review 큐의 MessageId와 일치한 발행=['ready']; 본문의 stage=draft
observed: NotFound
PASS: 같은 본문이라도 review 구독은 ready 속성이 붙은 발행만 받았습니다
CLEAN: 주제와 두 큐 없음
```

## 결과 읽기와 정리 {#cleanup}

결과의 `draft`와 `ready`는 큐가 돌려준 속성값이 아닙니다. 큐에서 읽은 SNS `MessageId`를 발행 당시의 ID와 대조해 어떤 발행이 도착했는지 표시한 값입니다. 수신 봉투에 `stage` 속성까지 보존됐는지는 검사하지 않았습니다. 표준 큐의 수신 순서는 판정하지 않습니다. AWS에서는 필터 정책의 추가·변경이 모두 반영되기까지 최대 15분이 걸릴 수 있어 이 로컬 폴링 시간을 그대로 적용할 수 없습니다. 큐 정책이나 IAM 권한을 시험하는 실습도 아닙니다.

**이해 확인:** 본문만 보고 필터를 적용했다면 검토 큐에는 몇 건이 올까요? 답: 두 본문의 stage가 모두 draft이므로 0건입니다. 이 실습에서 검토 큐에 와야 하는 1건은 본문이 아니라 발행 속성이 ready인 메시지입니다.

Floci 2.6.0 구현 문서: [sns](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sns.md), [sqs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md)
