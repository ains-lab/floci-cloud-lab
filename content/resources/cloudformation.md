---
title: "CloudFormation"
linkTitle: "구성·변경 · 공식표 031"
description: "여러 자원을 템플릿 하나로 만들고 같은 묶음으로 변경·정리할 때 씁니다."
role: "configure"
api: "DescribeStacks"
keywordsText: "구성·변경 템플릿에 논리 자원 이름과 유형을 적고 스택 이름, 필요한 매개변수와 권한을 정합니다. DescribeStacks로 스택 이름을 조회해 StackStatus와 Outputs를 읽습니다. 변경 세트의 예고와 완료된 변경은 구분합니다. 템플릿이 만든 SQS 큐의 실제 URL을 출력으로 넘깁니다. 앱이 사용할 수 있는지는 큐 API로 그 URL을 다시 조회합니다. "
weight: 31
url: /resources/cloudformation.html
---

## 최소 구성 {#setup}

템플릿에 논리 자원 이름과 유형을 적고 스택 이름, 필요한 매개변수와 권한을 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeStacks`로 스택 이름을 조회해 `StackStatus`와 `Outputs`를 읽습니다. 변경 세트의 예고와 완료된 변경은 구분합니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws cloudformation describe-stacks --stack-name demo-stack --query "Stacks[0].StackStatus"
```

## 응용과 연계 {#apply}

템플릿이 만든 SQS 큐의 실제 URL을 출력으로 넘깁니다. 앱이 사용할 수 있는지는 큐 API로 그 URL을 다시 조회합니다.

함께 읽기: [SQS]({{< relref "resources/sqs.md" >}}) · [Cloud Control API]({{< relref "resources/cloud-control-api.md" >}}) · [AWS Config]({{< relref "resources/aws-config.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/cloudformation.md) — 공식 지원표 31번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeStacks` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/describe-stacks.html)
- [실제 기록 · 실습 9 · 스택을 지우면 SQS 큐도 사라질까?]({{< relref "lab-09-cloudformation.md" >}})
- [실제 기록 · 실습 40 · 인프라 변경안을 실제 큐 생성과 구별하기]({{< relref "lab-40-changeset-preview.md" >}})
