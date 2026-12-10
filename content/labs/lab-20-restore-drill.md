---
title: "실습 20 · 백업이 아니라 복원한 데이터로 복구 훈련 통과하기"
description: "사진 검수 기록을 백업한 뒤 실수로 한 항목을 지우고 새 항목을 추가합니다. 원본을 덮지 않고 옆 테이블로 복원해 백업 시점과 현재를 비교합니다."
weight: 20
url: /lab-20-restore-drill.html
---

사진 검수 기록을 백업한 뒤 실수로 한 항목을 지우고 새 항목을 추가합니다. 원본을 덮지 않고 옆 테이블로 복원해 백업 시점과 현재를 비교합니다.

## 어떤 API를 왜 연결할까? {#flow}

**운영 상황:** 백업 상태가 `AVAILABLE`이어도 원하는 시점의 업무 데이터를 읽을 수 있는지는 아직 모릅니다. 실제 원본 대신 고유 이름의 실습 원본과 복구용 테이블만 사용합니다.

1. `PutItem`으로 `cover=approved`를 저장하고 `CreateBackup`을 요청합니다. `DescribeBackup`에서 `AVAILABLE`을 확인한 뒤에만 원본을 변경합니다.
2. 원본에서 `cover`를 지우고 `later=new`를 씁니다. `RestoreTableFromBackup`의 대상은 **다른 이름**입니다. 복원 대상이 `ACTIVE`가 될 때까지 확인합니다.
3. `GetItem(ConsistentRead=True)`로 두 테이블에서 **두 키 모두** 확인합니다. 복구본에는 사라졌던 항목이 있어야 하고, 반대로 백업 뒤에 추가된 항목은 없어야 합니다.

**운영 참고:** [AWS 설명 · 별도 테이블로 복원](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Restore.Tutorial.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/20-restore-drill.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 20-restore-drill.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/20-restore-drill.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/20-restore-drill.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 06:12:47 KST] GET /_floci/health
[2026-12-11 06:12:47 KST] restore_table_from_backup {"TargetTableName": "photo-2c2c1bc62f65-restore", "BackupArn": "arn:aws:dynamodb:us-east-1:000000000000:table/photo-2c2c1bc62f65/backup/01796937046409-cd872b5b"}
RESULT: restored: cover=approved; later=absent
RESULT: live: cover=absent; later=new
PASS: restored table matches snapshot; live table retains subsequent changes
observed: ResourceNotFoundException
observed: ResourceNotFoundException
observed: BackupNotFoundException
CLEAN: backup and both tables absent
```

## 결과 읽기와 정리 {#cleanup}

원본 테이블은 삭제나 교체 없이 최신 상태를 유지한 채 복구본과 나란히 조회됐습니다. 판정 뒤에만 두 실습 테이블과 백업을 삭제하고 다시 조회했습니다. 운영에서는 복구 시점·소요 시간, 인덱스·권한·스트림·애플리케이션 재연결까지 별도 기준으로 점검해야 합니다. 이 작은 표로 RTO나 RPO를 측정하지 않았습니다.

**이해 확인:** 복구본에 `later`가 없어도 합격일까요? 이 항목은 백업 뒤에 썼습니다. 데이터가 무조건 많은 것보다 **지정한 시점이 맞는지**가 중요합니다.

Floci 2.6.0 구현 문서: [DynamoDB](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md)
