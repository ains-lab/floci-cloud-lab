---
title: "실습 18 · 새 설정을 검증한 뒤 현재 시크릿으로 승격하기"
description: "운영 앱의 기본 읽기는 그대로 두고 교체 후보만 먼저 점검합니다. 후보를 저장하는 호출과 소비자에게 공개하는 호출을 구분합니다."
weight: 18
url: /lab-18-secret-promotion.html
---

운영 앱의 기본 읽기는 그대로 두고 교체 후보만 먼저 점검합니다. 후보를 저장하는 호출과 소비자에게 공개하는 호출을 구분합니다.

## 어떤 API를 왜 연결할까? {#flow}

**운영 상황:** 외부 연동 자격 증명을 바꿀 때 값을 덮어쓴 뒤에야 오류를 발견하면 기존 소비자도 영향을 받습니다. Secrets Manager의 버전 레이블을 쓰면 후보를 준비한 동안 기본 독자를 기존 버전에 둘 수 있습니다. 여기서는 비밀번호 대신 합성 JSON을 써서 이 순서만 시험합니다.

1. `CreateSecret`으로 첫 버전을 만듭니다. `PutSecretValue(VersionStages=[AWSPENDING])`으로 후보를 넣고 버전을 지정하지 않은 `GetSecretValue`가 여전히 첫 버전인지 봅니다.
2. 점검자만 `AWSPENDING`을 읽어 구성 요소와 개정 번호를 검사합니다. 형식이나 값이 다르면 중단하므로 승격 호출에 도달하지 않습니다.
3. `UpdateSecretVersionStage`로 `AWSCURRENT`를 옮긴 뒤 기본 읽기와 `AWSPREVIOUS`를 각각 검사합니다. 값이나 키를 출력하지 않고 판정만 남깁니다.

**운영 참고:** [AWS 설명 · 교체 함수의 단계와 버전 레이블](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotate-secrets_lambda-functions.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/18-secret-promotion.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 18-secret-promotion.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/18-secret-promotion.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/18-secret-promotion.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 06:05:29 KST] GET /_floci/health
[2026-12-11 06:05:29 KST] put_secret_value VersionStages=[AWSPENDING]; value omitted
RESULT: candidate validated; default read still returns revision 1
[2026-12-11 06:05:29 KST] update_secret_version_stage {"SecretId": "/lab/gallery/photo-33999f7a067c", "VersionStage": "AWSCURRENT", "MoveToVersionId": "3e48fe10-8a34-4857-83a9-9f9bf7c08665", "RemoveFromVersionId": "f8dfdfdd-2c2b-4431-9398-4de3a018f80b"}
RESULT: default read = revision 2; previous read = revision 1
PASS: staging the candidate did not publish it; moving the current label did
observed: ResourceNotFoundException
CLEAN: disposable secret absent
```

## 결과 읽기와 정리 {#cleanup}

이번 판정은 버전 레이블과 **합성 값 검증**에 관한 것입니다. 실제 DB 비밀번호 변경·접속 시험·Lambda 자동 교체·클라이언트 캐시 갱신을 수행하지 않았습니다. 운영에서는 후보 자격으로 대상에 접속할 수 있는지 별도로 확인합니다. 마지막의 즉시 삭제는 이번에 만든 일회용 항목에만 적용합니다.

**이해 확인:** 후보를 쓴 직후 기본 읽기가 그대로라면 교체 실패일까요? 아직 승격 전이라면 정상입니다. 점검자는 기본 읽기 대신 `AWSPENDING`을 지정해야 합니다.

Floci 2.6.0 구현 문서: [Secrets Manager](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/secrets-manager.md)
