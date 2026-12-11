---
title: "Amazon Data Lifecycle Manager"
linkTitle: "관측·복구 · 공식표 057"
description: "디스크 백업을 주기적으로 만들고 오래된 복사본을 정리하려 할 때 대상과 보관 기준을 정책으로 정합니다."
role: "observe"
api: "GetLifecyclePolicy"
keywordsText: "관측·복구 DLM 실행 역할의 ARN으로 EBS 스냅샷 정책 하나를 만듭니다. 대상은 backup=true 태그가 있는 볼륨, 주기는 24시간, 보관 수는 7개로 정하고 PolicyId를 기록합니다. GetLifecyclePolicy의 PolicyId에 방금 받은 ID를 넣습니다. Policy.PolicyDetails에서 TargetTags로 대상 볼륨을, Schedules의 RetainRule.Count로 남길 복사본 수를 확인합니다. EC2에서 주문 DB의 EBS 볼륨 태그가 정책의 backup=true와 맞는지 대조합니다. Floci는 일정을 실행하거나 스냅샷을 만들고 삭제하지 않으므로 실제 백업과 복구는 별도 시험이 필요합니다. "
weight: 57
url: /resources/amazon-data-lifecycle-manager.html
---

## 최소 구성 {#setup}

DLM 실행 역할의 ARN으로 EBS 스냅샷 정책 하나를 만듭니다. 대상은 backup=true 태그가 있는 볼륨, 주기는 24시간, 보관 수는 7개로 정하고 PolicyId를 기록합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetLifecyclePolicy`의 PolicyId에 방금 받은 ID를 넣습니다. Policy.PolicyDetails에서 TargetTags로 대상 볼륨을, Schedules의 RetainRule.Count로 남길 복사본 수를 확인합니다.

## 응용과 연계 {#apply}

EC2에서 주문 DB의 EBS 볼륨 태그가 정책의 backup=true와 맞는지 대조합니다. Floci는 일정을 실행하거나 스냅샷을 만들고 삭제하지 않으므로 실제 백업과 복구는 별도 시험이 필요합니다.

함께 읽기: [EC2]({{< relref "resources/ec2.md" >}}) · [AWS Backup]({{< relref "resources/aws-backup.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/dlm.md) — 공식 지원표 57번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetLifecyclePolicy` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/dlm/get-lifecycle-policy.html)
