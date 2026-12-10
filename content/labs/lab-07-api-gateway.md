---
title: "실습 7 · GET /photos를 호출해 모의 응답 확인하기"
linkTitle: "실습 7 · GET /photos를 호출해 모의 응답 확인하기"
description: REST API 설정을 저장하는 것과 배포된 경로에서 응답을 받는 것을 구분합니다.
weight: 7
url: /lab-07-api-gateway.html
---

REST API 설정을 저장하는 것과 배포된 경로에서 응답을 받는 것을 구분합니다.

## 무엇을 비교하나? {#flow}

1. 전용 REST API의 `/photos`에 GET 메서드를 추가합니다. Lambda 대신 `MOCK` 통합을 선택합니다.
2. 메서드 응답과 통합 응답에 200 및 이 실행만의 사진 목록을 설정하고 `lab` 스테이지에 배포합니다.
3. SDK의 설정 조회 대신 배포 경로에 HTTP GET을 보내 상태 코드와 응답 JSON을 비교합니다.

## 직접 따라 하기 {#run}

터미널 A에서 [기존 Floci 연결 방법]({{< relref "install.md#connect" >}})대로 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 스크립트는 `127.0.0.1:4566`의 Floci 2.6.0인지 확인한 뒤 실행하며 실제 AWS 키는 필요 없습니다. [공통 연결 파일](labs/series/floci_lab.py)과 [이번 실습 코드](labs/series/07-api-gateway.py)를 같은 폴더에 각각 `floci_lab.py`와 `07-api-gateway.py`로 저장합니다. Python 3의 가상환경에서 다음과 같이 실행하세요. 격리 환경이라면 SDK를 먼저 준비합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 07-api-gateway.py
```

## 실습에 사용한 스크립트 {#scripts}

첫 번째 파일은 직접 실행하는 코드이고, `floci_lab.py`는 옆에 두고 불러오는 공통 파일입니다. 파일명을 펼치면 전체 코드를 볼 수 있습니다.

{{< lab-script "series/07-api-gateway.py" "이번 실습의 실행·검증 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 연결과 호출 시각 기록에 쓰는 공통 코드" >}}

## 실제 호출과 결과 {#result}

다음은 같은 실행에서 기록한 한국 시각(KST), SDK 메서드·인자, 확인한 값입니다. 매번 새 실습 이름을 쓰므로 그대로 입력할 필요는 없습니다. [전체 실행 기록](labs/series/07-api-gateway.txt)

```text
[2026-12-11 05:24:24 KST] GET /_floci/health
Floci 2.6.0 UP; lab = photo-48965737a461
[2026-12-11 05:24:24 KST] create_rest_api {"name": "photo-48965737a461"}
[2026-12-11 05:24:24 KST] get_resources {"restApiId": "c61cea0e91"}
[2026-12-11 05:24:24 KST] create_resource {"restApiId": "c61cea0e91", "parentId": "61768ee6", "pathPart": "photos"}
[2026-12-11 05:24:24 KST] put_method {"restApiId": "c61cea0e91", "resourceId": "abc5793c", "httpMethod": "GET", "authorizationType": "NONE"}
[2026-12-11 05:24:24 KST] put_method_response {"restApiId": "c61cea0e91", "resourceId": "abc5793c", "httpMethod": "GET", "statusCode": "200"}
[2026-12-11 05:24:24 KST] put_integration {"restApiId": "c61cea0e91", "resourceId": "abc5793c", "httpMethod": "GET", "type": "MOCK", "requestTemplates": {"application/json": "{\"statusCode\":200}"}}
[2026-12-11 05:24:24 KST] put_integration_response {"restApiId": "c61cea0e91", "resourceId": "abc5793c", "httpMethod": "GET", "statusCode": "200", "responseTemplates": {"application/json": "{\"photos\": [\"photo-48965737a461\"]}"}}
[2026-12-11 05:24:24 KST] create_deployment {"restApiId": "c61cea0e91", "stageName": "lab"}
[2026-12-11 05:24:24 KST] GET /restapis/c61cea0e91/lab/_user_request_/photos
HTTP 200 {'photos': ['photo-48965737a461']}
PASS: deployed GET returned the configured photo ID
[2026-12-11 05:24:24 KST] delete_rest_api {"restApiId": "c61cea0e91"}
[2026-12-11 05:24:24 KST] get_rest_api {"restApiId": "c61cea0e91"}
observed: NotFoundException
CLEAN: REST API absent
```

## 정리와 해석 {#cleanup}

응답에 보이는 사진 ID는 통합 응답 템플릿에 직접 넣은 값입니다. S3나 DynamoDB를 읽은 결과가 아닙니다. `PASS`는 위 비교를 통과한 시점, `CLEAN`은 정리 확인 또는 읽기 전용 실습 종료 시점입니다.

Floci 2.6.0 구현 문서: [api-gateway](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/api-gateway.md)
