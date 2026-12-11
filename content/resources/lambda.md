---
title: "Lambda"
linkTitle: "실행 · 공식표 009"
description: "사진 크기 조정처럼 요청이 왔을 때만 짧은 코드를 실행할 때 씁니다."
role: "run"
api: "GetFunctionConfiguration"
keywordsText: "실행 배포할 코드, 진입 함수인 핸들러, 런타임, 실행 역할을 정합니다. 이벤트를 받을 경로는 별도 설정입니다. GetFunctionConfiguration에 함수 이름을 넣고 Runtime, Handler, Role을 봅니다. 코드가 실제 동작했는지는 Invoke 응답과 생성물을 확인해야 합니다. SQS 작업이 가리키는 S3 원본을 함수가 읽고 썸네일을 별도 키에 씁니다. 호출 성공과 결과 파일 생성 여부를 따로 봅니다. 서버리스 람다 함수"
weight: 9
url: /resources/lambda.html
---

## 최소 구성 {#setup}

배포할 코드, 진입 함수인 핸들러, 런타임, 실행 역할을 정합니다. 이벤트를 받을 경로는 별도 설정입니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetFunctionConfiguration`에 함수 이름을 넣고 `Runtime`, `Handler`, `Role`을 봅니다. 코드가 실제 동작했는지는 `Invoke` 응답과 생성물을 확인해야 합니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws lambda get-function-configuration --function-name demo-thumbnail --query Runtime
```

## 응용과 연계 {#apply}

SQS 작업이 가리키는 S3 원본을 함수가 읽고 썸네일을 별도 키에 씁니다. 호출 성공과 결과 파일 생성 여부를 따로 봅니다.

함께 읽기: [SQS]({{< relref "resources/sqs.md" >}}) · [S3]({{< relref "resources/s3.md" >}}) · [SNS]({{< relref "resources/sns.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/lambda.md) — 공식 지원표 9번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetFunctionConfiguration` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/lambda/get-function-configuration.html)
- [실제 기록 · 실습 2 · Lambda로 사진을 줄여 S3에 저장하기]({{< relref "lab-02-thumbnail.md" >}})
- [실제 기록 · 실습 3 · 읽기 권한을 복구하고 실패한 사진 다시 처리하기]({{< relref "lab-03-retry.md" >}})
