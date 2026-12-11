---
title: "실습 58 · AI에 넘길 요청에서 고객 식별자 분리하기"
description: "고객 표식을 임시 토큰으로 바꾸고, 수신 쪽에서 받은 본문을 직접 읽습니다. 자유 서술 필드가 섞인 요청은 전송 전에 거절합니다."
weight: 58
url: /lab-58-tokenized-handoff.html
---

고객 표식을 임시 토큰으로 바꾸고, 수신 쪽에서 받은 본문을 직접 읽습니다. 자유 서술 필드가 섞인 요청은 전송 전에 거절합니다.

## 설계 선택과 호출 흐름 {#flow}

**AWS 사례:** [Istanbul Bridge Pattern, AWS Architecture Blog · 2026-12-07](https://aws.amazon.com/blogs/architecture/the-istanbul-bridge-pattern-aws-local-zones-as-a-pii-firewall-for-generative-ai/). 이 참조 구성은 로컬 영역 안에서 개인정보를 탐지·토큰화하고 정제된 요청만 모델로 보낸 뒤 응답의 토큰을 내부에서 원래 값으로 복원합니다. 이 실습은 **구조화된 요청 한 종류**만 받아 그 경계를 확인합니다.

1. 허용한 입력은 고객 표식과 업무 종류 두 필드입니다. 메모가 붙거나 업무 종류가 허용 목록에 없으면 내보내지 않습니다.
2. 정상 요청에는 무작위 토큰을 발급합니다. 원래 표식과의 대응은 내부 테이블에만 쓰고, 수신 역할을 맡은 큐에는 토큰·업무 종류만 보냅니다.
3. 수신 본문이 두 허용 필드와 값만 가졌는지 검사합니다. 수신한 토큰으로 내부 테이블을 다시 읽어 합성 고객 표식이 복원되는지 확인합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/sec_data_classification_identify_data.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/58-tokenized-handoff.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 58-tokenized-handoff.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/58-tokenized-handoff.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/58-tokenized-handoff.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 21:37:29 KST] GET /_floci/health
RESULT: 2 rejected inputs; recipient read only ref and task=refund; original subject absent
PASS: token from the received body resolves to the submitted synthetic subject in the local table
observed: ResourceNotFoundException
CLEAN: synthetic mapping table and receiver queue absent
```

## 결과 읽기와 정리 {#cleanup}

여기서 토큰은 요청별 무작위 식별자입니다. AWS 원문의 결정적 토큰화, 자유문 탐지·OCR, Local Zone, PrivateLink, Bedrock 추론을 구현한 것이 아닙니다. 큐와 테이블은 같은 로컬 에뮬레이터에 있습니다. 토큰화는 익명화가 아니며 매핑을 읽을 권한이 있으면 원래 표식을 알 수 있습니다.

**이해 확인:** 이 검사를 통과하면 상담 메모도 보내도 될까요? 아닙니다. 이 예의 안전성은 메모를 검사해 지우는 것이 아니라, 허용된 업무 코드 밖의 값을 전송하지 않는 데서 나옵니다.

Floci 2.6.0 구현 문서: [sqs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md), [dynamodb](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md)
