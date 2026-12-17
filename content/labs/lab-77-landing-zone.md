---
title: "실습 77 · 사진 서비스 계정을 발급하고 기준에서 벗어난 태그 복구하기"
description: "운영 계정의 자리와 인수 기준을 정하고, Floci 버킷에서 소유자 태그만 복구한 뒤 다른 태그가 그대로인지 확인합니다."
weight: 77
url: /lab-77-landing-zone.html
---

플랫폼 팀에 요청 한 건이 들어왔습니다. “사진 서비스가 운영 트래픽을 받을 공간을 만들어 주세요.” **계정 번호를 발급했다고 인수가 끝난 것은 아닙니다.** 운영팀이 누구에게 권한을 주고, 어디에 로그를 남기며, 문제가 생겼을 때 누구에게 연락할지 확인할 수 있어야 합니다.

이 실습에서 **계정 발급·폐기는 가상 요청서로 판단**합니다. 실제로 실행하는 부분은 Floci의 일회용 S3 버킷 태그 교정입니다. AWS 조직, GCP 프로젝트, Azure 구독을 만들거나 닫지 않습니다.

## 1. 발급 요청서에 인수 조건 쓰기 {#onboarding}

| 요청 번호 | 서비스 / 환경 | 데이터와 연결 | 책임 팀 | 선택 가능한 위치 |
|---|---|---|---|---|
| LZ-77 | `photo-prod` / 운영 | 비공개 원본, 앱에서만 읽기 | `photo-team` | `Workloads/Prod`, `Sandbox`, `Security` |

1. 운영자가 관리할 위치를 고르고, 나머지 두 곳이 맞지 않는 이유를 적으세요. AWS Organizations의 **관리 계정**은 조직 운영용입니다. `Security` OU에는 중앙 로그 보관·감사 계정을 분리하고, 사진 서비스는 **별도 멤버 계정**에 둡니다.
2. AWS Control Tower에서 대상 OU의 기준선과 등록 상태를 확인한 뒤 Account Factory로 발급을 요청한다고 가정하세요. Account Factory는 표준 계정을 발급하는 절차이고, 기준선(baseline)은 그 계정이 갖춰야 할 초기 설정입니다. 기존 계정의 온보딩은 새로 발급하는 대신 대상 OU에 등록하고 같은 기준을 검증합니다.
3. 다음 표를 인수 기준으로 쓰세요. `요청 → 플랫폼 팀 승인 → 발급·등록 → 기준선 재조회 → 서비스 팀 인수`의 각 단계에 담당자와 증거를 한 칸씩 적습니다. **연습 판정:** `Workloads/Prod`가 정답입니다. 중앙 로그 도착 증거가 없으면 발급 성공이어도 인수는 **보류**입니다.

## 2. 같은 기준을 세 클라우드에서 대조하기 {#baseline}

| 인수할 때 물어볼 것 | AWS | Google Cloud | Azure |
|---|---|---|---|
| 운영 공간은 어디에 놓았나? | Organizations → Workloads/Prod OU → 멤버 계정 | 조직 → 운영 폴더 → 프로젝트; 표준 프로젝트 생성 절차 | 테넌트 → 운영 관리 그룹 → 구독; subscription vending |
| 누가 권한을 위임할 수 있나? | OU의 SCP로 최대 권한 제한, 위임해 만드는 IAM 역할에는 permissions boundary 적용. 둘 다 권한을 부여하지 않음 | IAM 역할·조건으로 역할 부여 범위를 제한하고 Organization Policy로 허용할 리소스 설정 제한 | Azure RBAC 역할·범위로 위임 제한, Azure Policy를 관리 그룹에 할당해 하위 구독의 구성 평가·거부 |
| 소유자를 어떻게 찾나? (`TAG-01`) | 버킷 태그 `Owner=photo-team`; 필수 키 누락도 따로 탐지 | 지원 리소스의 label `owner=photo-team`; 정책 조건에 쓰는 Resource Manager 태그와 구별 | 지원 리소스의 태그 `Owner=photo-team`과 누락 탐지 정책 |
| 개발망과 운영망이 분리됐나? | 운영 VPC·서브넷·보안 그룹 | 운영 VPC·방화벽 정책 | 운영 VNet·서브넷·NSG |
| 중앙 감사 담당자가 기록을 읽을 수 있나? | CloudTrail → 로그 보관 계정 | Cloud Audit Logs → 집계 싱크 목적지 | Activity Log 진단 설정 → 중앙 로그 목적지 |

서비스 이름을 일대일로 치환하지 마세요. **검증 단위는 통제의 목적**입니다. 예를 들어 리소스 구성 제한은 사용자 권한을 부여하지 않고, 네트워크 분리는 OU나 폴더 위치만으로 입증되지 않습니다. 소유자 값, 승인된 역할, 허용 경로, 중앙 로그 한 건의 수신 기록을 각각 확인해야 합니다.

## 3. 태그가 빠진 자원 한 개 복구하기 {#run}

[설치 절차의 연결 단계]({{< relref "install.md#connect" >}})대로 `127.0.0.1:4566`에 Floci **2.6.0**을 연결합니다. [77번 스크립트](labs/series/77-landing-zone.py)와 [공통 파일](labs/series/floci_lab.py)을 빈 폴더에 저장한 후 실행하세요. Floci를 사용할 수 없다면 아래 실제 기록을 내려받아 변경 전후를 대조할 수도 있습니다.

```sh
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 77-landing-zone.py
```

스크립트는 **자신이 새로 만든 빈 버킷**에 환경·비용 태그만 붙여 기준 이탈(drift)을 재현합니다. S3의 태그 쓰기는 집합 전체를 교체하므로, `Owner`만 보낸다면 비용 태그까지 잃습니다. 기존 값을 읽고 `Owner`를 보태서 쓴 다음 다시 읽어 세 값을 검사합니다. 실제 공용 자원에서는 다른 작성자와의 동시 변경도 조율해야 합니다.

### 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/77-landing-zone.py" "일회용 버킷의 태그 대조·복구·정리" >}}

{{< lab-script "series/floci_lab.py" "Floci 전용 클라이언트와 한국 시각 기록" >}}

### 실제 Floci 결과 {#result}

[전체 기록: 시각 → API 인자 → 판정](labs/series/77-landing-zone.txt)에서 발췌했습니다. 고유 버킷 이름과 실행 시각은 매번 다릅니다.

```text
[2026-12-17 09:23:54 KST] GET /_floci/health
BEFORE: TAG-01 FAIL (Owner absent)
PASS: TAG-01 Owner=photo-team; Environment and CostCenter unchanged
observed: 404
CLEAN: disposable bucket absent
```

**제출할 한 줄:** `LZ-77 | TAG-01 | 대상 버킷 이름 | 전: Owner 없음 | 후: Owner=photo-team | 보존: Environment, CostCenter | 증거: 두 get_bucket_tagging 호출과 그 판정`. 이 기록은 태그 복구 증거이지 SCP 집행이나 전체 계정 준수 증거가 아닙니다.

## 4. 폐기 요청은 언제 반려할까? {#decommission}

가상 후속 요청입니다. 이전용 계정에서 사진은 이관했지만 중앙 로그의 보존 기간과 복원 시험 기록은 비어 있습니다. **지금 폐기할지 보류할지** 다음 체크리스트로 판정하세요.

- [ ] 서비스 소유자가 종료를 승인하고 트래픽·의존 시스템·과금 자원 목록을 대조했다.
- [ ] 보존 대상·기간·법적 보류를 확인했다. 계정 밖의 보관본을 독립된 권한으로 읽고, 필요한 데이터 복원을 시험했다.
- [ ] 배포와 신규 접근을 막고, 워크로드 자격 증명·피어링·공유를 회수했다. 감사 담당자의 보관본 접근은 남겼다.
- [ ] 독립 검토자가 증거를 확인한 뒤 계정 종료(또는 프로젝트·구독 종료)를 승인했다. 자산 대장과 청구 추적에는 종료 시각·증거 링크를 기록했다.

**대조 답:** 이번 요청은 보류입니다. 백업 존재와 복원 성공은 다릅니다. 누락 증거의 담당자와 재확인일을 남깁니다. 위에서 버킷을 삭제한 것은 실습 자원 정리일 뿐 계정 폐기가 아닙니다.

다음: [78 · 같은 서비스의 설계 변경 심사]({{< relref "lab-78-security-review.md" >}}). 참고: [AWS Account Factory](https://docs.aws.amazon.com/controltower/latest/userguide/account-factory.html) · [SCP 적용 범위](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html) · [IAM permissions boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) · [Google Cloud 리소스 계층](https://cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy) · [Azure 구독 발급](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/design-area/subscription-vending).
