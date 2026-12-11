---
title: "AppConfigData"
linkTitle: "구성·변경 · 공식표 095"
description: "앱이 현재 환경에 배포된 설정을 적절한 간격으로 읽을 때 쓰는 데이터 API입니다."
role: "configure"
api: "GetLatestConfiguration"
keywordsText: "구성·변경 AppConfig의 앱·환경·프로필을 준비하고 StartConfigurationSession으로 최초 조회 토큰을 얻습니다. GetLatestConfiguration에 세션 토큰을 넣고 설정 본문, NextPollConfigurationToken과 다음 조회 간격을 읽습니다. 변경이 없으면 본문이 비어 있을 수 있습니다. 소비 앱은 직전에 받은 설정을 보관하고 다음 토큰으로 갱신합니다. 빈 응답을 설정 삭제로 해석하지 않아야 기능 플래그가 뜻하지 않게 바뀌지 않습니다. "
weight: 95
url: /resources/appconfigdata.html
---

## 최소 구성 {#setup}

AppConfig의 앱·환경·프로필을 준비하고 `StartConfigurationSession`으로 최초 조회 토큰을 얻습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`GetLatestConfiguration`에 세션 토큰을 넣고 설정 본문, `NextPollConfigurationToken`과 다음 조회 간격을 읽습니다. 변경이 없으면 본문이 비어 있을 수 있습니다.

## 응용과 연계 {#apply}

소비 앱은 직전에 받은 설정을 보관하고 다음 토큰으로 갱신합니다. 빈 응답을 설정 삭제로 해석하지 않아야 기능 플래그가 뜻하지 않게 바뀌지 않습니다.

함께 읽기: [SSM]({{< relref "resources/ssm.md" >}}) · [AppConfig]({{< relref "resources/appconfig.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/appconfig.md?plain=1#L101) — 공식 지원표 95번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetLatestConfiguration` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/appconfigdata/get-latest-configuration.html)
