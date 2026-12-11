---
title: "Amazon Inspector"
linkTitle: "신원·권한 · 공식표 051"
description: "서버나 컨테이너 이미지에 대한 보안 검사가 어느 계정에서 켜져 있는지 점검할 때 씁니다."
role: "protect"
api: "BatchGetAccountStatus"
keywordsText: "신원·권한 실습 계정 하나에서 검사 대상 종류로 ECR을 선택해 Inspector를 켭니다. 활성 상태만 보려면 컨테이너 이미지까지 올릴 필요는 없습니다. BatchGetAccountStatus에 accountIds=[]를 넣으면 현재 계정을 조회합니다. accounts에서 accountId를 맞춘 뒤 resourceState.ecr.status를 봅니다. ENABLING은 활성화 중이고 ENABLED는 해당 검사 유형이 켜졌다는 뜻입니다. 배포 점검 앱에서 ECR 저장소의 소유 계정 ID와 Inspector 응답의 계정 ID를 맞추고 ECR 상태를 표시합니다. 로컬 활성 상태는 이미지가 검사를 통과했거나 취약점이 없다는 뜻이 아닙니다. "
weight: 51
url: /resources/amazon-inspector.html
---

## 최소 구성 {#setup}

실습 계정 하나에서 검사 대상 종류로 ECR을 선택해 Inspector를 켭니다. 활성 상태만 보려면 컨테이너 이미지까지 올릴 필요는 없습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`BatchGetAccountStatus`에 accountIds=[]를 넣으면 현재 계정을 조회합니다. accounts에서 accountId를 맞춘 뒤 resourceState.ecr.status를 봅니다. ENABLING은 활성화 중이고 ENABLED는 해당 검사 유형이 켜졌다는 뜻입니다.

## 응용과 연계 {#apply}

배포 점검 앱에서 ECR 저장소의 소유 계정 ID와 Inspector 응답의 계정 ID를 맞추고 ECR 상태를 표시합니다. 로컬 활성 상태는 이미지가 검사를 통과했거나 취약점이 없다는 뜻이 아닙니다.

함께 읽기: [ECR]({{< relref "resources/ecr.md" >}}) · [Security Hub]({{< relref "resources/security-hub.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/inspector2.md) — 공식 지원표 51번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `BatchGetAccountStatus` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/inspector2/batch-get-account-status.html)
