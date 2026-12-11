---
title: "KMS"
linkTitle: "신원·권한 · 공식표 021"
description: "앱이 비밀 키 원문을 직접 갖지 않고 데이터를 암호화하거나 복호화할 때 씁니다."
role: "protect"
api: "DescribeKey"
keywordsText: "신원·권한 키, 용도, 호출 역할과 키 정책을 정합니다. 별칭을 두면 앱의 설정에 키 ID 대신 이름을 쓸 수 있습니다. DescribeKey에 키 ID나 별칭을 넣고 KeyMetadata.KeyState와 KeyUsage를 확인합니다. 키 정보 조회는 복호화 권한 증거가 아닙니다. 앨범 메모를 암호화할 때 앨범 ID를 암호화 문맥으로 넣고 암호문만 S3에 저장합니다. 같은 문맥을 제시해야 읽을 수 있게 설계합니다. "
weight: 21
url: /resources/kms.html
---

## 최소 구성 {#setup}

키, 용도, 호출 역할과 키 정책을 정합니다. 별칭을 두면 앱의 설정에 키 ID 대신 이름을 쓸 수 있습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeKey`에 키 ID나 별칭을 넣고 `KeyMetadata.KeyState`와 `KeyUsage`를 확인합니다. 키 정보 조회는 복호화 권한 증거가 아닙니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws kms list-aliases --query "Aliases[].AliasName"
```

## 응용과 연계 {#apply}

앨범 메모를 암호화할 때 앨범 ID를 암호화 문맥으로 넣고 암호문만 S3에 저장합니다. 같은 문맥을 제시해야 읽을 수 있게 설계합니다.

함께 읽기: [S3]({{< relref "resources/s3.md" >}}) · [Secrets Manager]({{< relref "resources/secrets-manager.md" >}}) · [CloudHSM v2]({{< relref "resources/cloudhsm-v2.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/kms.md) — 공식 지원표 21번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeKey` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/kms/describe-key.html)
- [실제 기록 · 실습 38 · 암호문을 만든 앨범에서만 복호화하기]({{< relref "lab-38-context-ciphertext.md" >}})
