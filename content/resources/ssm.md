---
title: "SSM"
linkTitle: "구성·변경 · 공식표 001"
description: "앱을 다시 배포하지 않고 썸네일 너비 같은 설정을 이름으로 읽을 때 씁니다."
role: "configure"
api: "GetParameter"
keywordsText: "구성·변경 Parameter Store에 이름 /demo/width와 문자열 값 160을 저장하고 앱에 읽기 권한을 줍니다. GetParameter에 이름을 넣어 Parameter.Value와 Version을 읽습니다. 숫자가 필요한 앱은 문자열을 정수로 변환합니다. Lambda가 시작할 때 너비를 읽어 사진 크기를 조정합니다. 결과 크기와 함께 설정 버전을 기록하면 어떤 값으로 만든 사진인지 추적할 수 있습니다. "
weight: 1
url: /resources/ssm.html
---

## 최소 구성 {#setup}

Parameter Store에 이름 `/demo/width`와 문자열 값 `160`을 저장하고 앱에 읽기 권한을 줍니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetParameter`에 이름을 넣어 `Parameter.Value`와 `Version`을 읽습니다. 숫자가 필요한 앱은 문자열을 정수로 변환합니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws ssm get-parameter --name /demo/width --query Parameter.Value
```

## 응용과 연계 {#apply}

Lambda가 시작할 때 너비를 읽어 사진 크기를 조정합니다. 결과 크기와 함께 설정 버전을 기록하면 어떤 값으로 만든 사진인지 추적할 수 있습니다.

함께 읽기: [Lambda]({{< relref "resources/lambda.md" >}}) · [AppConfig]({{< relref "resources/appconfig.md" >}}) · [AppConfigData]({{< relref "resources/appconfigdata.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/ssm.md) — 공식 지원표 1번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetParameter` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/ssm/get-parameter.html)
- [실제 기록 · 실습 8 · 사진 설정을 읽고 요청 ID로 로그 찾기]({{< relref "lab-08-settings-logs.md" >}})
- [실제 기록 · 실습 16 · 최신 사진 목록을 지우지 않고 게시 버전 되돌리기]({{< relref "lab-16-release-pointer.md" >}})
