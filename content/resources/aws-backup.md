---
title: "AWS Backup"
linkTitle: "관측·복구 · 공식표 122"
description: "백업을 어디에 보관했고 어떤 복구 지점을 선택할 수 있는지 관리할 때 씁니다."
role: "observe"
api: "ListBackupVaults"
keywordsText: "관측·복구 백업 보관소, 백업 대상, 계획이나 일회성 작업을 준비합니다. 복원에는 보관된 복구 지점이 필요합니다. ListBackupVaults로 보관소 이름을 고른 뒤 ListRecoveryPointsByBackupVault로 그 안의 복구 지점을 확인합니다. DynamoDB 테이블을 다른 이름으로 복원한 뒤 같은 키의 값을 비교합니다. 보관소가 존재하는 것과 데이터를 되살릴 수 있는 것은 다릅니다. "
weight: 122
url: /resources/aws-backup.html
---

## 최소 구성 {#setup}

백업 보관소, 백업 대상, 계획이나 일회성 작업을 준비합니다. 복원에는 보관된 복구 지점이 필요합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListBackupVaults`로 보관소 이름을 고른 뒤 `ListRecoveryPointsByBackupVault`로 그 안의 복구 지점을 확인합니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws backup list-backup-vaults --query "BackupVaultList[].BackupVaultName"
```

## 응용과 연계 {#apply}

DynamoDB 테이블을 다른 이름으로 복원한 뒤 같은 키의 값을 비교합니다. 보관소가 존재하는 것과 데이터를 되살릴 수 있는 것은 다릅니다.

함께 읽기: [DynamoDB]({{< relref "resources/dynamodb.md" >}}) · [Amazon Data Lifecycle Manager]({{< relref "resources/amazon-data-lifecycle-manager.md" >}}) · [EC2]({{< relref "resources/ec2.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/backup.md) — 공식 지원표 122번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `ListBackupVaults` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/backup/list-backup-vaults.html)
