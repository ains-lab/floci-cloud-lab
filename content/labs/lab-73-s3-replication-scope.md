---
title: "실습 73 · 보고서 접두사에만 같은 리전 S3 복제 설정하기"
description: "두 버킷의 버전 관리, S3가 사용할 역할, 보고서를 선별할 규칙을 따로 확인합니다."
weight: 73
url: /lab-73-s3-replication-scope.html
---

두 버킷의 버전 관리, S3가 사용할 역할, 보고서를 선별할 규칙을 따로 확인합니다.

## 설계 선택과 호출 흐름 {#flow}

**SAA-C03 2.2 · 자체 연습문제**

같은 리전의 두 버킷을 사용합니다. 새 reports/ 객체 버전은 복사하되 원본의 일반 삭제로 생기는 삭제 마커는 복제하지 않으려면? (두 가지 선택)

- A. 목적지의 버전 관리를 끈다.
- B. 두 버킷의 버전 관리를 활성화한다.
- C. 원본 버킷에 만료 정책만 둔다.
- D. 복제 역할과 reports/ 규칙을 지정하고 삭제 마커 복제는 비활성화한다.
- E. 클라이언트가 목적지 URL을 알 수 있도록 DNS 별칭만 만든다.

**정답: B, D.** 버전 관리와 복제 권한이 전제이고, 접두사와 삭제 마커 설정으로 대상을 좁힙니다. 만료·DNS·버전 관리 해제는 복제 경로를 만들지 않습니다.

**실행에서 볼 것:** 새 버킷 둘에서 버전 관리 전후를 읽습니다. 복제 규칙이 없는 상태와 생성 후의 역할·목적지·접두사·삭제 마커 설정을 비교합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-requirements.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/73-s3-replication-scope.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 73-s3-replication-scope.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/73-s3-replication-scope.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/73-s3-replication-scope.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 22:11:24 KST] GET /_floci/health
observed: ReplicationConfigurationNotFoundError
RESULT: both buckets versioned; saved replication rule reports/ -> photo-1f84879ebd94-copy ; delete-marker replication disabled
PASS: the source configuration names the intended role, prefix and same-region destination
observed: 404
observed: 404
observed: NoSuchEntity
CLEAN: both buckets and replication role absent
```

## 결과 읽기와 정리 {#cleanup}

Floci의 S3 복제 API는 설정만 보관하며 자동 복사를 수행하지 않습니다. 따라서 목적지 바이트·복제 지연·IAM 권한 집행을 검증하지 않았습니다. 같은 리전 복제는 리전 전체 장애 대비가 아니며 과거 객체 소급 복제도 이 규칙만으로 증명되지 않습니다.

**이해 확인:** 운영에서 복제 완료를 무엇으로 판정할까요? 규칙 저장 응답이 아니라 목적지 객체 버전과 실제 데이터를 확인해야 합니다.

Floci 2.6.0 구현 문서: [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md), [iam](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/iam.md)
