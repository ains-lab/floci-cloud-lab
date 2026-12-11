---
title: "EC2"
linkTitle: "실행 · 공식표 083"
description: "운영체제와 실행 프로그램을 직접 선택할 가상 서버가 필요할 때 씁니다."
role: "run"
api: "DescribeInstances"
keywordsText: "실행 이미지, 인스턴스 유형, 서브넷, 보안 그룹을 정합니다. 게스트 실행 가능 여부는 로컬 백엔드 설정에 따릅니다. DescribeInstances에 인스턴스 ID를 넣고 Reservations[].Instances[]의 상태와 서브넷 ID를 확인합니다. running 표기만으로 앱 응답을 단정하지 않습니다. 로드 밸런서에 서버를 연결할 때 EC2 상태 외에 대상 그룹의 상태 점검 결과와 앱 응답을 함께 봅니다. "
weight: 83
url: /resources/ec2.html
---

## 최소 구성 {#setup}

이미지, 인스턴스 유형, 서브넷, 보안 그룹을 정합니다. 게스트 실행 가능 여부는 로컬 백엔드 설정에 따릅니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeInstances`에 인스턴스 ID를 넣고 `Reservations[].Instances[]`의 상태와 서브넷 ID를 확인합니다. `running` 표기만으로 앱 응답을 단정하지 않습니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws ec2 describe-instances --query "Reservations[].Instances[].InstanceId"
```

## 응용과 연계 {#apply}

로드 밸런서에 서버를 연결할 때 EC2 상태 외에 대상 그룹의 상태 점검 결과와 앱 응답을 함께 봅니다.

함께 읽기: [Amazon Data Lifecycle Manager]({{< relref "resources/amazon-data-lifecycle-manager.md" >}}) · [AWS Backup]({{< relref "resources/aws-backup.md" >}}) · [EFS]({{< relref "resources/efs.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/ec2.md) — 공식 지원표 83번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeInstances` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-instances.html)
- [실제 기록 · 실습 62 · 주소가 바뀌는 앱만 DB 포트에 허용하기]({{< relref "lab-62-tier-security-groups.md" >}})
- [실제 기록 · 실습 72 · 중단 가능한 배치만 EC2 Spot으로 분리하기]({{< relref "lab-72-spot-launch-template.md" >}})
