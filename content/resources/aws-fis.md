---
title: "AWS FIS"
linkTitle: "관측·복구 · 공식표 123"
description: "통제된 장애 시험에서 예상한 보호 장치가 작동하는지 평가할 때 씁니다."
role: "observe"
api: "GetExperiment"
keywordsText: "관측·복구 격리한 시험 대상, 실험 템플릿, 중단 조건을 정합니다. 기록 조회는 실험 시작을 요구하지 않습니다. 기존 실험 ID로 GetExperiment를 호출해 experiment.state와 중단 조건을 읽습니다. 로컬 기록은 실제 장애의 증거가 아닙니다. CloudWatch 경보를 시험 중단 조건으로 연결합니다. 실험 기록의 종료 시각과 경보 이력을 나란히 놓아 중단 이유를 확인합니다. "
weight: 123
url: /resources/aws-fis.html
---

## 최소 구성 {#setup}

격리한 시험 대상, 실험 템플릿, 중단 조건을 정합니다. 기록 조회는 실험 시작을 요구하지 않습니다.

## 사용법: 무엇을 넣고 무엇을 볼까? {#use}

기존 실험 ID로 `GetExperiment`를 호출해 `experiment.state`와 중단 조건을 읽습니다. 로컬 기록은 실제 장애의 증거가 아닙니다.

## 응용과 연계 {#apply}

CloudWatch 경보를 시험 중단 조건으로 연결합니다. 실험 기록의 종료 시각과 경보 이력을 나란히 놓아 중단 이유를 확인합니다.

함께 읽기: [CloudWatch Metrics]({{< relref "resources/cloudwatch-metrics.md" >}}) · [EC2]({{< relref "resources/ec2.md" >}})

## 근거와 확인 범위 {#sources}

- [Floci 지원 호출과 제약](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/fis.md) — 공식 지원표 123번. 구성 설명과 예시는 실행 기록이 아닙니다.
- [AWS CLI: `GetExperiment` 입력과 응답](https://docs.aws.amazon.com/cli/latest/reference/fis/get-experiment.html)
