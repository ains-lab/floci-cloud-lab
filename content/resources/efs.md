---
title: "EFS"
linkTitle: "데이터 · 공식표 082"
description: "여러 서버에서 같은 디렉터리를 파일시스템으로 마운트해야 할 때 씁니다."
role: "data"
api: "DescribeFileSystems"
keywordsText: "데이터 파일시스템, 접근할 서브넷의 마운트 대상, NFS 연결을 허용하는 보안 그룹을 준비합니다. DescribeFileSystems에 파일시스템 ID를 주고 FileSystems의 상태를 읽습니다. DescribeMountTargets로 마운트 대상의 서브넷을 별도로 찾습니다. EC2 편집기 두 대가 같은 파일을 읽어야 한다면 각 가용 영역의 마운트 대상을 확인합니다. 대상 존재와 실제 파일 읽기는 다른 점검입니다. "
weight: 82
url: /resources/efs.html
---

## 최소 구성 {#setup}

파일시스템, 접근할 서브넷의 마운트 대상, NFS 연결을 허용하는 보안 그룹을 준비합니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeFileSystems`에 파일시스템 ID를 주고 `FileSystems`의 상태를 읽습니다. `DescribeMountTargets`로 마운트 대상의 서브넷을 별도로 찾습니다.

**로컬 조회 예시** · [설치 안내]({{< relref "install.md#connect" >}})의 포트 포워딩과 터미널 B의 `labaws` 함수(가짜 키·루프백 전용)를 먼저 준비하세요. 예시 이름은 본인의 실습 자원으로 바꿉니다. 목록이 비어 있으면 일치하는 자원이 없다는 뜻입니다.

```bash
labaws efs describe-file-systems --query "FileSystems[].FileSystemId"
```

## 응용과 연계 {#apply}

EC2 편집기 두 대가 같은 파일을 읽어야 한다면 각 가용 영역의 마운트 대상을 확인합니다. 대상 존재와 실제 파일 읽기는 다른 점검입니다.

함께 읽기: [EC2]({{< relref "resources/ec2.md" >}}) · [Lambda]({{< relref "resources/lambda.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/efs.md) — 공식 지원표 82번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeFileSystems` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/efs/describe-file-systems.html)
- [실제 기록 · 실습 66 · 두 AZ의 편집기가 같은 파일을 열 때 필요한 마운트 대상]({{< relref "lab-66-efs-zonal-mount-targets.md" >}})
