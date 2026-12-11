---
title: "실습 37 · 색인과 미리보기 결과가 모두 준비된 뒤 알림 한 건 보내기"
description: "사진 입력을 두 갈래로 나눠 색인 정보와 미리보기 너비를 계산합니다. 한쪽이 실패하면 알림이 없는지, 둘 다 성공하면 구독 큐가 어떤 집계 본문을 받는지 비교합니다."
weight: 37
url: /lab-37-parallel-publish.html
---

사진 입력을 두 갈래로 나눠 색인 정보와 미리보기 너비를 계산합니다. 한쪽이 실패하면 알림이 없는지, 둘 다 성공하면 구독 큐가 어떤 집계 본문을 받는지 비교합니다.

## 설계 선택과 호출 흐름 {#flow}

1. `CreateQueue`, `CreateTopic`, `Subscribe`로 결과를 읽을 구독 큐를 연결합니다. `CreateRole`과 `PutRolePolicy`로 실행 역할에 이번 주제의 `sns:Publish`만 허용합니다.
2. `CreateStateMachine`의 `Fork`를 `Parallel`로 정의합니다. 첫 분기의 `Pass`는 사진 ID와 앨범을 고릅니다. 두 번째 분기의 `Choice`는 너비가 양수이면 `Pass`로 너비를 고르고 아니면 `Fail`로 끝납니다. 두 분기 모두 외부 서비스를 호출하지 않습니다.
3. `StartExecution`으로 같은 사진을 두 번 보냅니다. 너비 0인 대조 실행은 `DescribeExecution`에서 `FAILED`여야 합니다. `GetExecutionHistory`에 `BadWidth`가 있고 `Publish`는 없는지, 구독 큐도 비었는지 검사합니다.
4. 너비 320인 실행은 `ParallelStateSucceeded` 뒤에만 `Publish`로 넘어가야 합니다. `arn:aws:states:::sns:publish`의 `Message.parts`에 합류 결과 배열을 담습니다. `ReceiveMessage`로 받은 SNS 봉투의 주제·발행 ID를 실행 결과와 대조하고, 본문에 색인 객체와 너비 객체가 선언 순서대로 한 번씩 들어 있는지 확인합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/step-functions/latest/dg/state-parallel.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/37-parallel-publish.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 37-parallel-publish.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/37-parallel-publish.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/37-parallel-publish.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 11:50:50 KST] GET /_floci/health
RESULT: 너비=0; 실행=FAILED; 구독 큐 수신=0
RESULT: 수신한 집계 = {'parts': [{'photoId': 'photo-e5e48aaf18bd', 'album': 'demo'}, {'width': 320}]}
RESULT: 너비=320; 실행=SUCCEEDED; 구독 큐 수신=1
observed: StateMachineDoesNotExist
observed: NoSuchEntity
observed: NotFound
PASS: 실패한 실행은 발행하지 않았고 성공한 실행만 두 결과를 함께 보냈습니다
CLEAN: 상태 머신, 실행 역할, 주제와 큐 없음
```

## 결과 읽기와 정리 {#cleanup}

두 분기의 실제 종료 순서나 실행 시간은 비교하지 않습니다. 결과 배열의 순서는 분기 선언 순서입니다. 이 예제에는 Retry나 Catch가 없으며, 정상 경로에서 알림 한 건을 관찰하는 것이 재시도·장애 때의 중복 없는 발행을 보장하지는 않습니다.

**이해 확인:** 색인 결과가 먼저 완성됐는데 미리보기 너비가 0이면 부분 결과라도 전송될까요? 답: 전송되지 않습니다. 처리하지 않은 분기 실패로 Parallel 전체가 실패해 다음 Publish 상태에 도달하지 못합니다. 부분 결과를 허용하려면 실패를 분기 안에서 어떻게 처리할지 따로 정해야 합니다.

Floci 2.6.0 구현 문서: [step-functions](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/step-functions.md), [iam](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/iam.md), [sns](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sns.md), [sqs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md)
