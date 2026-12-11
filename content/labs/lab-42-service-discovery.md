---
title: "실습 42 · 고정 주소 대신 이름으로 사진 작업자 찾기"
description: "작업자 두 개의 논리 이름과 속성을 Cloud Map에 등록합니다. 인스턴스 한 개를 퇴역시킨 뒤 같은 서비스 이름에서 무엇이 발견되는지 봅니다."
weight: 42
url: /lab-42-service-discovery.html
---

작업자 두 개의 논리 이름과 속성을 Cloud Map에 등록합니다. 인스턴스 한 개를 퇴역시킨 뒤 같은 서비스 이름에서 무엇이 발견되는지 봅니다.

## 설계 선택과 호출 흐름 {#flow}

1. 운영자가 `CreateHttpNamespace`와 `CreateService`로 API 기반 이름 공간을 만듭니다. DNS 영역은 만들지 않습니다.
2. 작업자는 `RegisterInstance`로 자신을 등록합니다. 호출자는 `DiscoverInstances` 결과에서 두 ID와 각 작업자 속성을 대조합니다.
3. `DeregisterInstance`의 작업이 끝난 뒤 같은 이름을 재조회합니다. 남은 작업자만 보이면 등록부의 변경이 확인된 것입니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/cloud-map/latest/dg/what-is-cloud-map.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/42-service-discovery.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 42-service-discovery.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/42-service-discovery.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/42-service-discovery.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 12:00:22 KST] GET /_floci/health
RESULT: both worker attributes discovered; after deregistration only worker-a remains
PASS: unchanged service name resolved to the updated instance set
observed: ServiceNotFound
observed: NamespaceNotFound
CLEAN: registered instances removed, service and HTTP namespace absent
```

## 결과 읽기와 정리 {#cleanup}

로컬 Floci는 관리·검색 API 모두 `127.0.0.1:4566`에서 받습니다. 그래서 이 스크립트에서만 SDK가 검색 호스트 앞에 `data-`를 붙이지 않도록 설정합니다. 실제 AWS의 엔드포인트 설정을 바꾸는 절차가 아닙니다. HTTP 네임스페이스라는 이름은 발견 API를 썼다는 뜻입니다. 워커 프로세스나 HTTP 서버를 띄우지 않았으므로 등록된 대상의 가용성·트래픽 분배·DNS 캐시를 증명하지 않습니다.

**이해 확인:** 등록부에서 작업자를 찾았다는 것이 사진 처리까지 성공했다는 뜻일까요? 아닙니다. 실제 연결과 처리 결과는 그 다음 경계에서 따로 확인해야 합니다.

Floci 2.6.0 구현 문서: [cloudmap](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cloudmap.md)
