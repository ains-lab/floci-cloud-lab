---
title: "STS"
linkTitle: "신원·권한 · 공식표 015"
description: "명령을 보내기 전에 현재 어떤 계정과 역할로 서명하는지 확인할 때 씁니다."
role: "protect"
api: "GetCallerIdentity"
keywordsText: "신원·권한 의도한 실습용 세션, 리전, 로컬 엔드포인트를 준비합니다. 실제 AWS 자격 증명을 예시에 넣을 필요는 없습니다. GetCallerIdentity를 호출해 Account와 Arn을 대조합니다. 계정이 맞아도 개별 자원에 대한 권한은 별개입니다. 배포 스크립트가 CloudFormation 변경 전에 계정과 역할을 확인하도록 합니다. 기대한 계정이 아니면 쓰기 요청을 시작하지 않습니다. "
weight: 15
url: /resources/sts.html
---

## 최소 구성 {#setup}

의도한 실습용 세션, 리전, 로컬 엔드포인트를 준비합니다. 실제 AWS 자격 증명을 예시에 넣을 필요는 없습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetCallerIdentity`를 호출해 `Account`와 `Arn`을 대조합니다. 계정이 맞아도 개별 자원에 대한 권한은 별개입니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws sts get-caller-identity --query Account
```

## 응용과 연계 {#apply}

배포 스크립트가 CloudFormation 변경 전에 계정과 역할을 확인하도록 합니다. 기대한 계정이 아니면 쓰기 요청을 시작하지 않습니다.

함께 읽기: [CloudFormation]({{< relref "resources/cloudformation.md" >}}) · [IAM]({{< relref "resources/iam.md" >}}) · [AWS Sign-In]({{< relref "resources/aws-sign-in.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/sts.md) — 공식 지원표 15번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetCallerIdentity` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/sts/get-caller-identity.html)
