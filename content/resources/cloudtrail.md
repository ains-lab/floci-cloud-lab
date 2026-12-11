---
title: "CloudTrail"
linkTitle: "관측·복구 · 공식표 134"
description: "누가 어떤 API를 호출했는지 나중에 추적할 기록 경로를 정합니다."
role: "observe"
api: "DescribeTrails"
keywordsText: "관측·복구 추적 이름, 로그를 받을 S3 버킷, 기록할 이벤트 유형을 정합니다. DescribeTrails로 trailList의 버킷 이름과 리전을 확인합니다. 로깅 상태는 GetTrailStatus로, 특정 호출은 이벤트 기록으로 따로 확인합니다. 설정 변경을 조사할 때 이벤트의 호출 주체와 자원 이름을 배포 기록과 맞춥니다. 추적 설정이 보인다는 것만으로 해당 이벤트가 저장됐다고 단정하지 않습니다. "
weight: 134
url: /resources/cloudtrail.html
---

## 최소 구성 {#setup}

추적 이름, 로그를 받을 S3 버킷, 기록할 이벤트 유형을 정합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeTrails`로 `trailList`의 버킷 이름과 리전을 확인합니다. 로깅 상태는 `GetTrailStatus`로, 특정 호출은 이벤트 기록으로 따로 확인합니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws cloudtrail describe-trails --query "trailList[].S3BucketName"
```

## 응용과 연계 {#apply}

설정 변경을 조사할 때 이벤트의 호출 주체와 자원 이름을 배포 기록과 맞춥니다. 추적 설정이 보인다는 것만으로 해당 이벤트가 저장됐다고 단정하지 않습니다.

함께 읽기: [IAM Access Analyzer]({{< relref "resources/iam-access-analyzer.md" >}}) · [IAM]({{< relref "resources/iam.md" >}}) · [AWS Config]({{< relref "resources/aws-config.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/cloudtrail.md) — 공식 지원표 134번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeTrails` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/cloudtrail/describe-trails.html)
