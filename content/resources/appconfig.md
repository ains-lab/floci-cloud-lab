---
title: "AppConfig"
linkTitle: "구성·변경 · 공식표 094"
description: "앱 코드를 재배포하지 않고 기능 플래그나 동작 설정을 단계적으로 바꿉니다."
role: "configure"
api: "ListConfigurationProfiles"
keywordsText: "구성·변경 애플리케이션, 환경, 설정 프로필과 값의 버전을 준비합니다. 작성한 버전을 환경에 배포해야 앱이 읽을 수 있습니다. ListConfigurationProfiles에 애플리케이션 ID를 전달해 Items의 프로필 ID와 이름을 읽습니다. 목록 조회는 배포 완료와 다릅니다. 새 기능을 개발 환경에 먼저 배포한 뒤 AppConfigData로 그 환경의 값을 읽어 운영 환경의 값과 비교합니다. "
weight: 94
url: /resources/appconfig.html
---

## 최소 구성 {#setup}

애플리케이션, 환경, 설정 프로필과 값의 버전을 준비합니다. 작성한 버전을 환경에 배포해야 앱이 읽을 수 있습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`ListConfigurationProfiles`에 애플리케이션 ID를 전달해 `Items`의 프로필 ID와 이름을 읽습니다. 목록 조회는 배포 완료와 다릅니다.

## 응용과 연계 {#apply}

새 기능을 개발 환경에 먼저 배포한 뒤 AppConfigData로 그 환경의 값을 읽어 운영 환경의 값과 비교합니다.

함께 읽기: [AppConfigData]({{< relref "resources/appconfigdata.md" >}}) · [SSM]({{< relref "resources/ssm.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/appconfig.md) — 공식 지원표 94번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `ListConfigurationProfiles` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/appconfig/list-configuration-profiles.html)
