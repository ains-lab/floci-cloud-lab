---
title: "CloudHSM v2"
linkTitle: "신원·권한 · 공식표 022"
description: "암호 키를 전용 하드웨어 보안 모듈에서 운용해야 할 때 클러스터를 관리합니다."
role: "protect"
api: "DescribeClusters"
keywordsText: "신원·권한 클러스터와 서브넷, 모듈이 놓일 가용 영역을 정합니다. 제어 API와 실제 암호 연산 연결은 별도입니다. DescribeClusters에 클러스터 ID 필터를 주고 Clusters의 상태와 HSM 목록을 확인합니다. 에뮬레이터 결과로 보안 하드웨어를 검증할 수는 없습니다. 전용 키 저장소를 설계할 때 KMS 구성과 CloudHSM 클러스터 ID를 맞춥니다. 하드웨어 연결이나 가용성은 실제 환경에서 확인합니다. "
weight: 22
url: /resources/cloudhsm-v2.html
---

## 최소 구성 {#setup}

클러스터와 서브넷, 모듈이 놓일 가용 영역을 정합니다. 제어 API와 실제 암호 연산 연결은 별도입니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

`DescribeClusters`에 클러스터 ID 필터를 주고 `Clusters`의 상태와 HSM 목록을 확인합니다. 에뮬레이터 결과로 보안 하드웨어를 검증할 수는 없습니다.

## 응용과 연계 {#apply}

전용 키 저장소를 설계할 때 KMS 구성과 CloudHSM 클러스터 ID를 맞춥니다. 하드웨어 연결이나 가용성은 실제 환경에서 확인합니다.

함께 읽기: [KMS]({{< relref "resources/kms.md" >}}) · [ACM]({{< relref "resources/acm.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/cloudhsmv2.md) — 공식 지원표 22번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `DescribeClusters` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/cloudhsmv2/describe-clusters.html)
