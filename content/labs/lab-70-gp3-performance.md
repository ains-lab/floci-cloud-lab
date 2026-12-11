---
title: "실습 70 · 용량을 늘리지 않고 EBS gp3의 성능 설정 바꾸기"
description: "같은 32 GiB 볼륨 두 개에서 설정한 IOPS와 처리량을 비교합니다."
weight: 70
url: /lab-70-gp3-performance.html
---

같은 32 GiB 볼륨 두 개에서 설정한 IOPS와 처리량을 비교합니다.

## 설계 선택과 호출 흐름 {#flow}

**SAA-C03 3.1 · 자체 연습문제**

앱은 32 GiB면 충분하지만 기존의 3000 IOPS와 125 MiB/s 설정보다 큰 값이 필요합니다. 용량을 억지로 키우지 않을 선택은? (하나 선택)

- A. gp3의 IOPS와 처리량을 별도로 지정한다.
- B. 용량만 늘리고 성능 필드는 쓰지 않는다.
- C. 스냅샷 보존 기간부터 늘린다.
- D. 보안 그룹 인바운드 포트를 추가한다.

**정답: A.** gp3는 크기와 별도로 성능 값을 지정할 수 있습니다. 스냅샷·네트워크 규칙은 볼륨의 성능 설정이 아니고 단지 용량을 늘리는 것은 이 요구에 맞지 않습니다.

**실행에서 볼 것:** 같은 AZ·유형·크기의 볼륨 두 개를 만든 뒤 각각 3000/125, 6000/250 설정을 DescribeVolumes에서 읽습니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/ebs/latest/userguide/general-purpose.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/70-gp3-performance.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 70-gp3-performance.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/70-gp3-performance.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/70-gp3-performance.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 22:08:31 KST] GET /_floci/health
RESULT: volume type, GiB, configured IOPS and MiB/s: [('gp3', 32, 3000, 125), ('gp3', 32, 6000, 250)]
PASS: higher configured performance without changing storage size
CLEAN: both volumes absent
```

## 결과 읽기와 정리 {#cleanup}

관리 API를 검증했을 뿐 인스턴스에 연결하거나 I/O 지연·대역폭·요금을 측정하지 않았습니다. 앱이 얻는 처리량에는 인스턴스의 EBS 한도 등도 영향을 줍니다.

**이해 확인:** DescribeVolumes에서 6000 IOPS를 읽으면 앱이 실제로 그 값을 달성했다는 뜻인가요? 성능 설정과 워크로드 측정은 다릅니다.

Floci 2.6.0 구현 문서: [ec2](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ec2.md)
