---
title: "IAM"
linkTitle: "신원·권한 · 공식표 014"
description: "사람이나 앱이 어떤 자원에 어떤 일을 할 수 있는지 제한할 때 씁니다."
role: "protect"
api: "ListRoles"
keywordsText: "신원·권한 호출 주체와 역할, 역할을 맡을 수 있는 주체, 허용할 작업·자원을 정합니다. 신뢰 정책과 권한 정책은 다른 질문에 답합니다. ListRoles로 Roles의 역할 이름과 ARN을 찾습니다. 역할의 존재만으로 읽기나 삭제가 허용됐다고 판단하지 않습니다. Lambda에 원본 S3 접두사 읽기와 결과 접두사 쓰기만 허용합니다. 같은 역할로 허용해야 하는 작업과 거부해야 하는 작업을 나누어 시험합니다. "
weight: 14
url: /resources/iam.html
---

## 최소 구성 {#setup}

호출 주체와 역할, 역할을 맡을 수 있는 주체, 허용할 작업·자원을 정합니다. 신뢰 정책과 권한 정책은 다른 질문에 답합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListRoles`로 `Roles`의 역할 이름과 ARN을 찾습니다. 역할의 존재만으로 읽기나 삭제가 허용됐다고 판단하지 않습니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws iam list-roles --query "Roles[].RoleName"
```

## 응용과 연계 {#apply}

Lambda에 원본 S3 접두사 읽기와 결과 접두사 쓰기만 허용합니다. 같은 역할로 허용해야 하는 작업과 거부해야 하는 작업을 나누어 시험합니다.

함께 읽기: [Lambda]({{< relref "resources/lambda.md" >}}) · [S3]({{< relref "resources/s3.md" >}}) · [STS]({{< relref "resources/sts.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/iam.md) — 공식 지원표 14번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `ListRoles` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/iam/list-roles.html)
- [실제 기록 · 실습 12 · 읽기 전용 사용자가 원본을 지울 수 있을까?]({{< relref "lab-12-iam-readonly.md" >}})
- [실제 기록 · 실습 3 · 읽기 권한을 복구하고 실패한 사진 다시 처리하기]({{< relref "lab-03-retry.md" >}})
