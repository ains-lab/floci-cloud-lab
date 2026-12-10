---
title: "실습 11 · 목록 조회와 실제 실행 구분하기"
linkTitle: "실습 11 · 목록 조회와 실제 실행 구분하기"
description: EC2·RDS의 조회 결과와 Bedrock Runtime의 고정 응답을 읽고, 그것만으로는 무엇을 확인할 수 없는지 비교합니다.
weight: 11
url: /lab-11-api-boundaries.html
---

EC2·RDS의 조회 결과와 Bedrock Runtime의 고정 응답을 읽고, 그것만으로는 무엇을 확인할 수 없는지 비교합니다.

## 무엇을 비교하나? {#flow}

1. 임의의 실습 이름을 태그 필터로 써서 EC2 인스턴스를 조회합니다. 새 VM을 만들지 않으므로 일치하는 예약은 없어야 합니다.
2. RDS에서도 실습 이름에 해당하는 인스턴스만 찾습니다. 이 API는 데이터베이스 연결이나 SQL 질의가 아닙니다.
3. Bedrock Runtime의 `InvokeModel`에 서로 다른 질문을 보냅니다. Floci 2.6.0에서 이 호출은 프록시를 쓰지 않는 고정 응답 경로입니다. 응답 본문의 텍스트를 비교합니다.

## 직접 따라 하기 {#run}

터미널 A에서 [기존 Floci 연결 방법]({{< relref "install.md#connect" >}})대로 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 스크립트는 `127.0.0.1:4566`의 Floci 2.6.0인지 확인한 뒤 실행하며 실제 AWS 키는 필요 없습니다. [공통 연결 파일](labs/series/floci_lab.py)과 [이번 실습 코드](labs/series/11-api-boundaries.py)를 같은 폴더에 각각 `floci_lab.py`와 `11-api-boundaries.py`로 저장합니다. Python 3의 가상환경에서 다음과 같이 실행하세요. 격리 환경이라면 SDK를 먼저 준비합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 11-api-boundaries.py
```

## 실습에 사용한 스크립트 {#scripts}

첫 번째 파일은 직접 실행하는 코드이고, `floci_lab.py`는 옆에 두고 불러오는 공통 파일입니다. 파일명을 펼치면 전체 코드를 볼 수 있습니다.

{{< lab-script "series/11-api-boundaries.py" "이번 실습의 실행·검증 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 연결과 호출 시각 기록에 쓰는 공통 코드" >}}

## 실제 호출과 결과 {#result}

다음은 같은 실행에서 기록한 한국 시각(KST), SDK 메서드·인자, 확인한 값입니다. 매번 새 실습 이름을 쓰므로 그대로 입력할 필요는 없습니다. [전체 실행 기록](labs/series/11-api-boundaries.txt)

```text
[2026-12-11 05:28:58 KST] GET /_floci/health
Floci 2.6.0 UP; lab = photo-78fff73be43c
[2026-12-11 05:28:59 KST] describe_instances {"Filters": [{"Name": "tag:Name", "Values": ["photo-78fff73be43c"]}]}
EC2 matching reservations: 0
[2026-12-11 05:28:59 KST] describe_db_instances {"Filters": [{"Name": "db-instance-id", "Values": ["photo-78fff73be43c"]}]}
RDS matching instances: 0
[2026-12-11 05:28:59 KST] invoke_model {"modelId": "anthropic.claude-3-haiku-20240307-v1:0", "contentType": "application/json", "accept": "application/json", "body": "{\"anthropic_version\": \"bedrock-2023-05-31\", \"max_tokens\": 32, \"messages\": [{\"role\": \"user\", \"content\": \"Name one color.\"}]}"}
[2026-12-11 05:28:59 KST] invoke_model {"modelId": "anthropic.claude-3-haiku-20240307-v1:0", "contentType": "application/json", "accept": "application/json", "body": "{\"anthropic_version\": \"bedrock-2023-05-31\", \"max_tokens\": 32, \"messages\": [{\"role\": \"user\", \"content\": \"Name one animal.\"}]}"}
reply A: Floci stub response
reply B: Floci stub response
PASS: EC2/RDS queries returned empty; two distinct inputs returned the same text
CLEAN: read-only calls; no instance, database or model deployed
```

## 정리와 해석 {#cleanup}

여기서 확인한 것은 **관리 API 응답과 모의 응답 처리**입니다. 게스트 부팅, SQL 실행, AI 모델의 추론·정확도는 검증하지 않았습니다. `PASS`는 위 비교를 통과한 시점, `CLEAN`은 정리 확인 또는 읽기 전용 실습 종료 시점입니다.

Floci 2.6.0 구현 문서: [ec2](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ec2.md) · [rds](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/rds.md) · [bedrock-runtime](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/bedrock-runtime.md)
