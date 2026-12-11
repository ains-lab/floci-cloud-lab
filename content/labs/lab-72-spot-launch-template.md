---
title: "실습 72 · 중단 가능한 배치만 EC2 Spot으로 분리하기"
description: "API 서버의 기본 시작 템플릿을 그대로 두고 배치용 템플릿 버전에만 Spot 구매 조건을 넣습니다."
weight: 72
url: /lab-72-spot-launch-template.html
---

API 서버의 기본 시작 템플릿을 그대로 두고 배치용 템플릿 버전에만 Spot 구매 조건을 넣습니다.

## 설계 선택과 호출 흐름 {#flow}

**SAA-C03 4.2 · 자체 연습문제**

중단되면 안 되는 API와, 체크포인트에서 재개할 수 있는 비정기 배치가 있습니다. 배치에는 장기 약정이 어렵고 완료 시각은 유연합니다. 두 가지를 고르세요.

- A. 기존 기본 버전은 유지한다.
- B. API까지 Spot 전용으로 바꾼다.
- C. 배치 전용 버전에서 Spot을 명시한다.
- D. 배치 최대치만큼 3년 약정한다.
- E. 배치 체크포인트를 끄고 재시도를 금지한다.

**정답: A, C.** Spot은 중단을 감당할 수 있는 부하에 맞습니다. B와 E는 중단 조건과 충돌하고 D는 장기 약정 제약에 어긋납니다. 실제 배치 실행 주체가 사용할 버전도 명시해야 합니다.

**실행에서 볼 것:** 같은 인스턴스 유형의 두 템플릿 버전을 조회하고, 최신 버전이 Spot이어도 기본 버전 번호는 바뀌지 않았는지 확인합니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-purchasing-options.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/72-spot-launch-template.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 72-spot-launch-template.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/72-spot-launch-template.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/72-spot-launch-template.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 22:10:13 KST] GET /_floci/health
RESULT: same instance type; v1 default market, v2 Spot; default version remains 1
PASS: batch may explicitly choose Spot v2 without modifying the original template version
CLEAN: launch template absent; no instances were requested
```

## 결과 읽기와 정리 {#cleanup}

인스턴스·Auto Scaling 그룹·AMI는 배포하지 않은 설정 실험입니다. 중단 알림·작업 재시작·시장 가격 및 실제 절감액은 검증하지 않았습니다.

**이해 확인:** 최신 버전을 만들면 기존 실행 주체가 자동으로 Spot을 쓰나요? 기본·최신·고정 버전 지정의 차이를 확인하세요.

Floci 2.6.0 구현 문서: [ec2](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ec2.md)
