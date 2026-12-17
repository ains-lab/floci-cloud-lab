---
title: "실습 79 · 취약점 두 건 중 어느 건을 종결하고 무엇을 보고할까?"
description: "네 자산의 점검 범위와 두 취약점의 조치 기한을 대조하고, 재점검 증거가 있는 건만 닫아 경영진 보고서 한 장을 씁니다."
weight: 79
url: /lab-79-posture.html
---

“패치를 배포했습니다. 이제 티켓을 닫아도 될까요?” [78편]({{< relref "lab-78-security-review.md" >}})에서 심사한 사진 서비스의 **2026년 6월 10일 KST 마감 시점**으로 돌아갑니다. 할 일은 경보 수를 세는 것이 아니라, 점검에서 빠진 자산과 조치가 실제로 끝난 위험을 구분하는 것입니다.

**실행 범위:** 자료는 가상의 자산·탐지·조치 기록입니다. Python으로 표본을 집계하지만 보안 제품이나 고객 계정에 접속하지 않습니다. 아래 결과는 현대·메가존의 실제 운영 지표, 약정 SLA 또는 감사 의견이 아닙니다.

## 1. 자산 대장과 수집 기록을 맞추기 {#inventory}

표의 각 행은 이 실습이 정한 **한 환경의 지정 워크로드 한 개**입니다. 전체 조직을 대표하거나 계정 안의 모든 서비스를 검사했다는 뜻이 아닙니다. 각 건의 지역·수집 범위도 함께 보세요.

| 자산 대장 | 6월 10일 모의 수집 기록 | 취약점 집계에서 할 일 |
|---|---|---|
| AWS `photo-prod`, us-east-1 | Inspector `I-11`과 Security Hub의 전달본 `SH-11`: 같은 이미지·라이브러리 `image-lib-A`, 원본 ID `I-11`. AWS Config의 `TAG-01` 평가 메모는 `Owner=photo-team`. GuardDuty 탐지기는 수집 중이며 해당 기간 이 워크로드의 위협 경보는 0건. | 두 취약점 알림을 **`V-01` 하나**로 묶는다. Config는 설정 상태, GuardDuty는 위협 신호다. 두 결과를 패치 완료 증거로 쓰지 않는다. |
| GCP `photo-print`, asia-northeast3 | Security Command Center 수집 결과 `SCC-22`: 작업자 라이브러리 `worker-lib-B`. 패치 배포 기록은 있고 재점검 결과는 없음. | 새 티켓 `V-02`. `V-01`과 서비스가 연관돼도 대상·문제가 다르다. |
| Azure `photo-archive`, Korea Central | Defender for Cloud의 해당 자산 점검이 완료됐고 이번 범위의 취약점 발견 0건. | **점검됨, 열린 취약점 없음**으로 집계한다. |
| GCP `photo-dr`, asia-northeast3 | 자산 대장에는 있으나 수집 연결이 빠져 점검 완료 기록이 없음. | **미점검**. 0건이나 준수로 집계하지 않는다. |

**직접 판정:** 집계 화면의 행 수, 고유 취약점 수, 점검한 자산 수는 왜 다를까요? 원본 ID와 대상·문제·시점을 비교하세요. 서로 다른 경보를 같은 자산이라는 이유만으로 합치지 않습니다. [입력 JSON](labs/series/79-sample.json)은 위 표에서 **중복을 확인한 후** 만든 티켓 대장입니다. `sources`는 원본과 전달본의 추적용 목록입니다. 프로그램이 서로 다른 제품의 원문을 자동 대조하는 것은 아닙니다.

## 2. SLA를 계산하고 재점검 증거로 종결하기 {#tickets}

**연습 규칙:** 최초 탐지일에 달력 일수로 Critical 1일, High 7일, Medium 30일, Low 90일을 더합니다. 기한 당일 마감까지 허용하고 다음 날짜부터 초과입니다. 패치 배포일이 아니라 **같은 자산·같은 문제의 재점검 통과일**로 종결 시한을 판정합니다. 실제 환경에서는 고객이 승인한 기준, 근무일·시간대, 상향 보고 규칙을 먼저 정합니다.

| 티켓 | 담당자 · 최초 탐지 | 조치·재점검 증거 카드(모의) | 판정할 질문 |
|---|---|---|---|
| `V-01` High | `photo-team` · 6월 1일 | 6월 5일 이미지 교체. `R-11`: 6월 6일 `photo-prod`의 `image-lib-A` 재점검에서 미검출(`clear`). | 기한은 며칠이며, 원본과 전달본을 몇 건으로 닫을까? |
| `V-02` Critical | `print-team` · 6월 8일 | 6월 9일 패치 기록만 있음. 재점검 ID 없음. | 6월 10일에 종결·미종결 중 무엇이며, 누가 어떤 증거를 제출할까? |

[예외 EX-01]({{< relref "lab-78-security-review.md#decisions" >}})은 `photo-prod`의 파트너 비밀 교체 자동화만 대상으로 합니다. 유효 기간 안이라도 GCP 라이브러리 취약점 `V-02`의 기한을 멈추거나 종결 근거로 사용할 수 없습니다.

### 직접 계산해서 비교하기 {#scripts}

[실행 파일](labs/series/79-posture.py)과 [입력 JSON](labs/series/79-sample.json)을 같은 폴더에 저장하세요. Python 3 표준 라이브러리만 사용합니다. 먼저 손으로 판정한 후 실행합니다.

```sh
python3 79-posture.py
```

{{< lab-script "series/79-posture.py" "모의 자료의 점검 범위·기한·재점검 증거 집계" >}}

[로컬 실행 기록](labs/series/79-posture.txt)의 결과입니다. `checked_without_open_vulnerabilities`는 **이번 점검 범위에 열린 취약점이 없는 자산**이며 전체 통제 준수율이 아닙니다.

```text
V-01 CLOSED due=2026-06-08 owner=photo-team
V-02 OPEN_OVERDUE due=2026-06-09 owner=print-team
coverage=3/4; checked_without_open_vulnerabilities=2; unassessed=1
closed=1; open=1; open_overdue=1
```

**반대로 시험하기:** `79-sample.json`을 `no-recheck.json`으로 복사해 `V-01`의 `recheck` 값만 `null`로 바꿉니다. `python3 79-posture.py no-recheck.json`을 실행하면 패치 날짜는 그대로인데도 열린 기한 초과가 2건으로 늘어야 합니다. 원본 표본은 보존하세요.

## 3. 통제를 감사 증거에 연결하기 {#audit}

아래는 [NIST SP 800-53 Rev. 5](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)를 **연습용 참조 체계로 고른 예**입니다. 현대나 메가존이 이 체계를 채택했다는 뜻은 아닙니다. 실제 감사에는 고객이 지정한 체계·버전·통제 ID, 적용 범위와 보존 기간을 받아 매핑하고 통제 소유자의 검토를 받습니다.

| 연습용 통제 매핑 | 증거 묶음: 날짜·대상·수집 출처와 판정 | 확정할 수 없는 것 |
|---|---|---|
| RA-5 · 취약점 모니터링·스캔 | 자산 대장 4행 ↔ 6월 10일 수집 기록. AWS·GCP 운영·Azure는 3/4, GCP DR은 미점검. 원본 `I-11`과 전달본 `SH-11` 연결을 보존. | 미점검 범위의 취약점 유무 |
| SI-2 · 결함 조치 | `V-01`: `I-11` → 6월 5일 변경 기록 → 6월 6일 `R-11` → 기한 내 종결. `V-02`: 변경 기록만 있어 미종결. | 패치 기록만으로 실제 위험 제거 |
| CM-8 · 구성요소 목록 | `photo-prod` 대장과 소유자 통제를 대조. [77편 태그 재조회]({{< relref "lab-77-landing-zone.md#result" >}})는 Floci 버킷 하나에서 증거를 어떻게 남기는지 보여 주는 **별도 실습 기록**. | 태그 하나로 전체 자산 대장 완전성 또는 실제 고객 통제 준수 |

**제출물:** 표의 한 행을 골라 `고객 체계·버전 / 통제 ID / 자산·범위 / 관측 시각 / 출처·원본 ID / 증거 위치 / 판정·누락 / 검토자`를 채우세요. 교육용 원본은 JSON과 위 증거 카드입니다. 실제 감사에서는 검토자용 접근 통제·보존·무결성 확인이 가능한 보관소 링크를 쓰고, 공개 보고서에는 원문 경보나 고객 자산 식별자를 넣지 않습니다.

## 4. 현대·메가존 경영진에게 무엇을 결정해 달라고 할까? {#report}

**모의 1쪽 보고 · 2026-06-10 KST / 사진 서비스 표본만**

- **범위:** 표본 4개 중 3개 점검(75%). 2개는 점검 범위에 열린 취약점이 없고, 1개는 열린 Critical이 있다. 나머지 1개는 미점검이라 판단할 수 없다.
- **위험:** 고유 취약점 2건 중 1건은 재점검 후 기한 내 종결. 나머지 Critical 1건은 기한 초과다. 배포는 끝났지만 재점검 증거가 없고, 적용할 수 있는 예외도 없다.
- **메가존 운영 리더에게 요청:** `print-team`과 당일 재점검 시간을 확보하고, 플랫폼 팀에는 DR 수집 복구 담당을 지정한다. 다음 보고에는 재점검 원본과 DR의 첫 점검 완료 기록을 첨부한다.
- **현대 서비스 위험 책임자에게 요청:** 재점검 전 인쇄 연계 확대를 보류할지 결정한다. 계속 운영해야 한다면 영향·보완 조치·기한을 별도 승인받고, 그 승인과 취약점 종결은 분리한다.

공식 서비스 참고: [Inspector → Security Hub CSPM 전달](https://docs.aws.amazon.com/inspector/latest/user/securityhub-integration.html) · [Google Security Command Center 탐지 소스](https://cloud.google.com/security-command-center/docs/concepts-security-sources) · [Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-cloud-introduction).
