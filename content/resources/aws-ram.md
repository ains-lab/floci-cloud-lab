---
title: "AWS RAM"
linkTitle: "비용·거버넌스 · 공식표 117"
description: "소유권을 넘기지 않고 다른 계정에 특정 자원을 공유할 때 씁니다."
role: "govern"
api: "GetResourceShares"
keywordsText: "비용·거버넌스 공유할 자원, 소유 계정, 받을 계정이나 조직을 한 공유 묶음에 지정합니다. GetResourceShares의 resourceOwner를 SELF로 두고 이름·상태를 읽습니다. 받은 공유를 볼 때는 OTHER-ACCOUNTS를 씁니다. 네트워크 계정이 VPC 서브넷을 공유하면 앱 계정은 허용된 서브넷 ID를 배포 설정에 씁니다. 공유 상태와 참여 계정의 작업 권한을 각각 확인합니다. "
weight: 117
url: /resources/aws-ram.html
---

## 최소 구성 {#setup}

공유할 자원, 소유 계정, 받을 계정이나 조직을 한 공유 묶음에 지정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetResourceShares`의 `resourceOwner`를 `SELF`로 두고 이름·상태를 읽습니다. 받은 공유를 볼 때는 `OTHER-ACCOUNTS`를 씁니다.

## 응용과 연계 {#apply}

네트워크 계정이 VPC 서브넷을 공유하면 앱 계정은 허용된 서브넷 ID를 배포 설정에 씁니다. 공유 상태와 참여 계정의 작업 권한을 각각 확인합니다.

함께 읽기: [Organizations]({{< relref "resources/organizations.md" >}}) · [EC2]({{< relref "resources/ec2.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/ram.md) — 공식 지원표 117번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetResourceShares` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/ram/get-resource-shares.html)
