---
title: "실습 22 · DNS 카나리 설정을 바꾸고 원래 레코드로 되돌리기"
description: "갤러리의 기존 버전과 시험 버전에 같은 DNS 이름을 부여합니다. 가중치를 100:0에서 95:5로 바꿨다가 원래 주소·TTL·가중치로 돌아왔는지 관리 API로 확인합니다."
weight: 22
url: /lab-22-dns-canary.html
---

갤러리의 기존 버전과 시험 버전에 같은 DNS 이름을 부여합니다. 가중치를 100:0에서 95:5로 바꿨다가 원래 주소·TTL·가중치로 돌아왔는지 관리 API로 확인합니다.

## 어떤 API를 왜 연결할까? {#flow}

**운영 상황:** 새 버전을 전면 공개하기 전에 일부 DNS 응답만 새 주소로 유도하려 합니다. 장애 신호가 보이면 이전 설정으로 돌려야 하므로 운영자는 변경하기 **전에** 레코드 전체를 읽어 둡니다. 여기서는 실제 도메인 대신 `.example.` 아래 임시 영역과 문서용 IP 주소를 씁니다.

| 단계 | 운영자가 호출하는 API | 재조회에서 확인할 것 |
|---|---|---|
| 기준 저장 | `CreateHostedZone` → `ChangeResourceRecordSets(CREATE)` | 같은 이름·유형의 A 레코드 두 개. `SetIdentifier`는 `stable`과 `canary`, 가중치는 100과 0 |
| 일부 전환 설정 | 두 레코드를 한 변경 묶음으로 `UPSERT` → `GetChange` | `INSYNC` 뒤 `ListResourceRecordSets`에서 가중치 95와 5. 주소와 TTL 60초는 그대로 |
| 원복 | 저장해 둔 레코드 묶음을 다시 `UPSERT` | 다시 읽은 두 레코드가 변경 전 사본과 완전히 같음 |

95:5는 DNS가 두 대상을 고를 때 쓸 **상대 가중치**입니다. 사용자 100명 중 정확히 5명이 새 버전을 보게 하는 설정은 아닙니다. 여러 사용자가 리졸버의 캐시를 함께 쓸 수 있고, 설정을 되돌려도 캐시된 답은 곧바로 바뀌지 않습니다.

**운영 참고:** [AWS 설명 · 가중치 기반 라우팅](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-weighted.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/22-dns-canary.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 22-dns-canary.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/22-dns-canary.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/22-dns-canary.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 06:21:17 KST] GET /_floci/health
[2026-12-11 06:21:18 KST] get_change {"Id": "/change/CYS16SQHKM7S13"}
RESULT: initial weights: stable=100, canary=0
[2026-12-11 06:21:18 KST] get_change {"Id": "/change/CDU8R24QLT0QTI"}
RESULT: trial weights: stable=95, canary=5; same endpoints and TTL
[2026-12-11 06:21:18 KST] get_change {"Id": "/change/C6S2XBVONNO12X"}
PASS: rollback restored both original A record sets, including targets, TTL and weights
[2026-12-11 06:21:18 KST] get_change {"Id": "/change/CD1JN2RL0JZ43H"}
observed: NoSuchHostedZone
CLEAN: lab A records and hosted zone absent
```

## 결과 읽기와 정리 {#cleanup}

이번 판정은 **관리 API가 보존한 설정**을 대상으로 합니다. 고정한 Floci 버전의 DNS는 가중치에 따른 응답 선택을 구현하지 않습니다. DNS 질의 비율·HTTP 트래픽·전파 소요 시간·새 버전의 정상 동작은 검증하지 않았고, 실제 DNS 서비스의 설정도 변경하지 않았습니다. 운영에서는 버전별 오류율과 지연을 따로 보고 확대 또는 롤백을 결정합니다.

**이해 확인:** 관리 API의 상태가 `INSYNC`이면 새 버전이 고객 요청의 5%를 정상 처리했다고 말할 수 있을까요? 여기서 확인한 것은 레코드 변경입니다. 고객 요청 수와 응답 결과는 서비스 측에서 따로 재야 합니다.

Floci 2.6.0 구현 문서: [Route 53](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/route53.md)
