---
title: 클라우드 실습 한눈에 보기
description: 로컬 Floci에서 S3에 사진을 올리고, SQS로 알림을 받은 뒤 Lambda로 썸네일을 만듭니다. 각 단계에서 무엇을 확인해야 하는지 따라가 보세요.
---

## 클라우드의 여덟 가지 역할

| 애플리케이션의 일 | 운영자의 일 |
|---|---|
| **연결** · 요청은 어디로 가는가? | **구성·변경** · 같은 환경을 다시 만들 수 있는가? |
| **실행** · 누가 썸네일을 만드는가? | **신원·권한** · 누가 원본을 읽어도 되는가? |
| **데이터** · 원본과 결과를 어디에 보관하는가? | **관측·복구** · 어디서 멈췄고 어떻게 다시 처리하는가? |
| **조정** · 업로드 후 다음 작업은 언제 시작하는가? | **비용·거버넌스** · 누가 자원과 지출을 책임지는가? |

[사진 처리 예제로 각 역할 살펴보기]({{< relref "cloud-map.md" >}})

## 첫 실습: 사진 한 장의 이동 경로

1. [S3에 사진을 올리고 SQS 알림 받기]({{< relref "lab-01-s3-sqs.md" >}}) — 사진 이름이 알림에 어떻게 남는지 확인합니다.
2. [Lambda로 썸네일 만들기]({{< relref "lab-02-thumbnail.md" >}}) — 원본과 축소본의 크기를 비교합니다.
3. [읽기 권한을 복구하고 재처리하기]({{< relref "lab-03-retry.md" >}}) — 실패한 작업이 다시 처리되는지 확인합니다.

1편은 Kubernetes에 설치한 Floci에서, 2·3편은 별도 VM에서 검증했습니다. [기초 과정의 나머지 실습]({{< relref "labs/_index.md#basics" >}})에서는 상태 기록, 알림, 로그, 비용, 권한을 다룹니다.

## 사진 앱에서 서비스를 함께 쓰는 네 가지 이유

| 배우고 싶은 것 | 조합 실습 |
|---|---|
| 같은 요청이 두 번 와도 첫 처리 기록 남기기 | [13 · SQS + DynamoDB]({{< relref "lab-13-idempotent-worker.md" >}}) |
| 검수할 사진만 작업 큐로 보내기 | [14 · Step Functions + SQS]({{< relref "lab-14-review-workflow.md" >}}) |
| 로그를 접수한 뒤 파일로 보관됐는지 검증하기 | [15 · Data Firehose + S3]({{< relref "lab-15-firehose-archive.md" >}}) |
| 업로드와 게시를 분리해 이전 버전으로 돌아가기 | [16 · S3 + Parameter Store]({{< relref "lab-16-release-pointer.md" >}}) |

## 현업 운영 패턴: 어떤 문제부터 풀까요? {#ops-patterns}

| 업무 상황 | 실습에서 확인할 것 |
|---|---|
| 큰 파일을 앱 서버가 중계하지 않게 하고 싶다 | [17 · S3 직접 업로드]({{< relref "lab-17-direct-upload.md" >}}) — URL을 발급한 시점과 파일이 저장된 시점을 구분합니다. |
| 기존 소비자에게 영향을 주지 않고 새 값을 점검하고 싶다 | [18 · Secrets Manager 버전 승격]({{< relref "lab-18-secret-promotion.md" >}}) — 후보를 읽는 점검자와 기본 버전을 읽는 앱을 비교합니다. |
| 작업자가 오류를 남겼는데 당직 알림이 오지 않는다 | [19 · CloudWatch → SNS → SQS]({{< relref "lab-19-oncall-alarm.md" >}}) — 오류 지표와 수신 큐의 경보를 따로 확인합니다. |
| 삭제한 데이터를 복구하되 현재 테이블은 그대로 두고 싶다 | [20 · DynamoDB 백업 복원]({{< relref "lab-20-restore-drill.md" >}}) — 복구본과 현재 테이블에서 같은 두 키를 읽습니다. |
| 배포 뒤 작업자가 마지막 처리 위치부터 이어 읽어야 한다 | [21 · Kinesis + DynamoDB]({{< relref "lab-21-stream-checkpoint.md" >}}) — 마지막 레코드를 다시 읽는 방식과 그 다음부터 읽는 방식을 비교합니다. |
| 새 버전의 DNS 가중치를 시험한 뒤 원래대로 돌리고 싶다 | [22 · Route 53 카나리 설정]({{< relref "lab-22-dns-canary.md" >}}) — 변경 전후 레코드를 대조합니다. 실제 트래픽 비율은 측정하지 않습니다. |

## 설계 문제와 통합 사례

| 찾는 내용 | 바로가기 |
|---|---|
| 일관성·격리, 저장·조회, 메시지 처리 | [아키텍처 패턴]({{< relref "labs/_index.md#architecture-patterns" >}}) |
| 웹 3계층, 제조 IoT, 데이터 품질 | [플랫폼·산업별 실습]({{< relref "labs/_index.md#domains" >}}) |
| RAG, 에이전트, 배치 추론, 배포 전 평가 | [AI 아키텍처 선택]({{< relref "labs/_index.md#ai-patterns" >}}) |
| 운영자가 겪은 문제와 설계 근거 | [현장 질문]({{< relref "labs/_index.md#field-patterns" >}}) · [AWS 공식 사례]({{< relref "labs/_index.md#aws-practices" >}}) |
| 자격시험의 조건별 설계 연습 | [Associate · 기본 설계 선택]({{< relref "labs/_index.md#saa" >}}) · [Professional · SAP-C03 시나리오]({{< relref "labs/sap-c03.md" >}}) |
| 주문 접수부터 처리·복구·매출 분석까지 | [대표 실무 아키텍처 통합 실습]({{< relref "labs/_index.md#capstones" >}}) |

## 지원 여부와 사용법 찾기

- **설치한 버전에서 지원하나요?** [Floci 2.6.0 지원 목록]({{< relref "aws-service-catalog.md#count" >}})은 설치 버전의 서비스·API 146개를 다룹니다.
- **어떻게 호출하나요?** [리소스·API 가이드]({{< relref "resources/_index.md" >}})는 이후 추가된 두 항목을 포함한 148개의 사용법을 설명합니다.

이 사이트는 실습 환경에 접속하지 않는 공개 문서입니다.
