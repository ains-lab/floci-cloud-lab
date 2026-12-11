---
title: "GuardDuty"
linkTitle: "신원·권한 · 공식표 043"
description: "계정에 의심스러운 활동을 찾는 탐지기가 설정됐는지 점검할 때 리전별 탐지기 목록을 봅니다."
role: "protect"
api: "ListDetectors"
keywordsText: "신원·권한 실습 계정에서 쓸 리전을 하나 고르고 그 리전에 Enable=true인 탐지기 하나를 만듭니다. 생성 응답의 DetectorId를 보관합니다. ListDetectors를 탐지기를 만든 리전에서 MaxResults=1로 호출합니다. DetectorIds에 생성 때 받은 ID가 있는지 봅니다. ID가 있다는 것은 탐지기가 등록됐다는 뜻입니다. 보안 점검 앱이 목록에서 얻은 ID를 GetDetector에 넘겨 Status까지 읽도록 합니다. Floci는 탐지기 설정을 반환하지만 트래픽 분석이나 악성코드 검사 결과는 만들지 않습니다. "
weight: 43
url: /resources/guardduty.html
---

## 최소 구성 {#setup}

실습 계정에서 쓸 리전을 하나 고르고 그 리전에 Enable=true인 탐지기 하나를 만듭니다. 생성 응답의 DetectorId를 보관합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListDetectors`를 탐지기를 만든 리전에서 MaxResults=1로 호출합니다. DetectorIds에 생성 때 받은 ID가 있는지 봅니다. ID가 있다는 것은 탐지기가 등록됐다는 뜻입니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws guardduty list-detectors --query DetectorIds
```

## 응용과 연계 {#apply}

보안 점검 앱이 목록에서 얻은 ID를 `GetDetector`에 넘겨 Status까지 읽도록 합니다. Floci는 탐지기 설정을 반환하지만 트래픽 분석이나 악성코드 검사 결과는 만들지 않습니다.

함께 읽기: [Security Hub]({{< relref "resources/security-hub.md" >}}) · [Amazon Detective]({{< relref "resources/amazon-detective.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/guardduty.md) — 공식 지원표 43번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `ListDetectors` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/guardduty/list-detectors.html)
