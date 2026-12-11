---
title: "실습 66 · 두 AZ의 편집기가 같은 파일을 열 때 필요한 마운트 대상"
description: "파일 시스템 수와 마운트 대상 수는 다릅니다. 하나의 EFS 파일 시스템에 두 번째 마운트 대상을 추가하고, 대상이 놓인 서브넷의 AZ를 확인합니다."
weight: 66
url: /lab-66-efs-zonal-mount-targets.html
---

파일 시스템 수와 마운트 대상 수는 다릅니다. 하나의 EFS 파일 시스템에 두 번째 마운트 대상을 추가하고, 대상이 놓인 서브넷의 AZ를 확인합니다.

## 설계 선택과 호출 흐름 {#flow}

**SAA-C03 영역 3 · 고성능 아키텍처 설계 / 과제 3.1 · 고성능 또는 확장 가능한 스토리지 솔루션 결정**

**자체 연습문제 (4개 중 1개 선택).** 자막 편집 작업자가 한 VPC의 두 AZ에서 같은 프로젝트 디렉터리를 쓴다. 복사본을 동기화하는 작업 없이 같은 파일을 NFS로 열어야 하고, 각 AZ의 작업자가 다른 AZ의 마운트 대상을 경유하지 않아야 한다. 어느 구성을 고를까?

- A. AZ마다 Regional EFS 파일 시스템을 따로 만들고 같은 디렉터리 이름을 쓴다.
- B. Regional EFS 파일 시스템 하나에 첫 번째 AZ의 마운트 대상만 두고 양쪽에서 사용한다.
- C. Regional EFS 파일 시스템 하나에 각 AZ의 서브넷을 하나씩 골라 마운트 대상을 하나씩 둔다.
- D. 한 AZ에 EBS 볼륨을 만들고 Multi-Attach로 다른 AZ의 서버에도 연결한다.

**정답: C.** 파일 시스템 ID가 하나여야 같은 파일 공간을 공유하며, 마운트 대상은 그 공간에 접근하는 진입점이다. A는 경로 이름만 같을 뿐 파일 시스템이 다르다. B로도 같은 파일 시스템을 가리킬 수 있지만 둘째 AZ에 로컬 진입점이 없다. D의 Multi-Attach는 같은 AZ 안에서 지원되는 블록 볼륨 기능이지 AZ를 넘는 NFS 공유가 아니다.

**실습 절차와 판정:** EC2에서 같은 VPC의 `us-east-1a`, `us-east-1b` 서브넷을 조회하고, AZ를 지정하지 않은 암호화된 EFS 파일 시스템을 하나 만든다. 첫 서브넷에 마운트 대상을 만든 뒤 같은 파일 시스템 ID로 `DescribeMountTargets`를 호출하고, 두 번째 서브넷에 추가한 뒤 다시 호출한다. 두 응답의 대상 ID와 서브넷 ID를 비교한다. 파일 시스템 ID는 그대로이고 EC2 서브넷 기준 AZ 목록만 `[a]`에서 `[a, b]`로 늘어야 한다. 정리할 때 두 대상을 삭제한 뒤 빈 목록을 읽고 파일 시스템을 지운다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/efs/latest/ug/accessing-fs.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/66-efs-zonal-mount-targets.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 66-efs-zonal-mount-targets.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/66-efs-zonal-mount-targets.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/66-efs-zonal-mount-targets.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 22:04:34 KST] GET /_floci/health
RESULT: fs-e184f4d8065a4ddbb ; mount targets = 1 ; subnet AZs = ['us-east-1a']
RESULT: fs-e184f4d8065a4ddbb ; mount targets = 2 ; subnet AZs = ['us-east-1a', 'us-east-1b']
PASS: the second mount target adds a second AZ without changing the file system ID
observed: FileSystemNotFound
CLEAN: mount target list empty before file system deletion; file system absent
```

## 결과 읽기와 정리 {#cleanup}

Floci의 EFS는 메타데이터만 제공한다. NFS를 마운트하거나 파일을 쓰지 않으므로 실제로 양쪽에서 같은 내용을 읽었다는 증거는 아니다. 지연 시간, AZ 간 트래픽·요금, 장애 시 접근 가능 여부도 측정하지 않는다.

**이해 확인:** 같은 AZ에 편집기용 서브넷이 하나 더 생기면 그 서브넷에도 마운트 대상을 만들까요? 같은 VPC와 AZ의 클라이언트는 그 AZ의 대상을 공유합니다. 실제 접속에는 경로와 보안 그룹 설정도 맞아야 합니다.

Floci 2.6.0 구현 문서: [efs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/efs.md), [ec2](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ec2.md)
