---
title: 실습
description: 사진 처리부터 멀티클라우드 보안 운영까지, 일곱 과정에서 실행 기록과 모의 심사 자료를 확인하세요.
weight: 4
url: /labs/
tracks:
  - {id: basics, first: 1, title: 사진 앱으로 배우는 기초}
  - {id: operations, first: 13, title: 서비스 조합과 운영}
  - {id: patterns, first: 23, title: 아키텍처 설계 패턴}
  - {id: cases, first: 48, title: 분야별 사례와 AI}
  - {id: exam, first: 59, title: AWS SAA 시험 대비}
  - {id: projects, first: 74, title: 실무 아키텍처 통합 실습}
  - {id: governance, first: 77, title: 멀티클라우드 보안 운영}
---

## 아키텍처 패턴 바로가기 {#architecture-patterns}

운영 문제에 맞는 과정을 고르세요. 이 페이지의 번호순 목록에는 각 실습의 요약과 실행 기록이 있습니다.

- **일관성·격리**: [23 · 사진 상태와 발행할 이벤트를 한 번에 기록하기]({{< relref "lab-23-transactional-outbox.md" >}}) / [24 · 큐에는 사진 대신 보관 위치를 보내기]({{< relref "lab-24-claim-check.md" >}}) / [25 · 두 편집자가 같은 사진을 수정할 때 덮어쓰기 막기]({{< relref "lab-25-optimistic-lock.md" >}}) / [26 · 미리보기 작업을 일괄 내보내기 적체에서 분리하기]({{< relref "lab-26-worker-bulkhead.md" >}}) / [27 · 같은 사진 바이트를 해시 주소 하나로 보관하기]({{< relref "lab-27-content-addressed.md" >}})

- **저장·조회**: [28 · 나눠 올린 사진은 언제 한 객체가 될까?]({{< relref "lab-28-multipart-commit.md" >}}) / [29 · 삭제된 사진을 재업로드 없이 복구하기]({{< relref "lab-29-delete-marker.md" >}}) / [30 · 검수 대기 사진만 보이는 희소 인덱스 만들기]({{< relref "lab-30-sparse-review-index.md" >}}) / [31 · 앨범의 쓰기 기록과 조회용 집계 분리하기]({{< relref "lab-31-cqrs-projection.md" >}}) / [32 · 번들에서 원하는 사진 바이트만 읽기]({{< relref "lab-32-byte-range.md" >}})

- **메시지·워크플로**: [33 · 앨범별 FIFO: 같은 편집 번호를 다시 보내면?]({{< relref "lab-33-fifo-groups.md" >}}) / [34 · 작업자가 멈추면 같은 사진을 누가 이어받을까?]({{< relref "lab-34-visibility-lease.md" >}}) / [35 · 본문은 같은데 검토 큐에는 왜 한 건만 올까?]({{< relref "lab-35-subscription-filter.md" >}}) / [36 · 이벤트 원본을 바꾸지 않고 작업 큐의 스키마 바꾸기]({{< relref "lab-36-event-schema-adapter.md" >}}) / [37 · 색인과 미리보기 결과가 모두 준비된 뒤 알림 한 건 보내기]({{< relref "lab-37-parallel-publish.md" >}})

- **보호·운영**: [38 · 암호문을 만든 앨범에서만 복호화하기]({{< relref "lab-38-context-ciphertext.md" >}}) / [39 · 원본 버전에 보존 표시를 걸어 영구 삭제 막기]({{< relref "lab-39-version-legal-hold.md" >}}) / [40 · 인프라 변경안을 실제 큐 생성과 구별하기]({{< relref "lab-40-changeset-preview.md" >}}) / [41 · 오류와 지연이 함께 발생할 때만 경보 올리기]({{< relref "lab-41-composite-alarm.md" >}}) / [42 · 고정 주소 대신 이름으로 사진 작업자 찾기]({{< relref "lab-42-service-discovery.md" >}})

- **비동기 애플리케이션**: [43 · 먼저 도착한 응답을 올바른 요청에 연결하기]({{< relref "lab-43-correlated-replies.md" >}}) / [44 · 처리 접수와 완료를 작업 ID로 분리하기]({{< relref "lab-44-async-job.md" >}}) / [45 · 인쇄 주문이 거절되면 예약한 수량 돌려놓기]({{< relref "lab-45-saga-compensation.md" >}}) / [46 · 같은 시각의 사진도 빠지지 않는 앨범 페이지 만들기]({{< relref "lab-46-timeline-cursor.md" >}}) / [47 · 놓친 변경을 원본과 색인의 대조로 복구하기]({{< relref "lab-47-index-reconciliation.md" >}})

## 플랫폼·산업별 실습 {#domains}

플랫폼은 여러 업종이 공유하는 구조이고, 산업 사례는 각 업무에서 지켜야 할 규칙을 다룹니다. 각 행에서 실제 흐름과 판정 근거를 확인하세요.

| 분야 | 실습 |
|---|---|
| 웹 서비스 | [48 · 웹 3계층: 화면의 주문이 데이터베이스에 남기까지]({{< relref "lab-48-web-three-tier.md" >}}) |
| 제조 IoT | [53 · IoT 섀도: 서버에서 바꾼 수집 주기를 장치도 적용했을까?]({{< relref "lab-53-iot-shadow.md" >}}) |
| 데이터 플랫폼 | [54 · 데이터 품질: 잘못된 주문 한 줄 때문에 전부 버려야 할까?]({{< relref "lab-54-lake-quarantine.md" >}}) |

## AI 아키텍처 선택 안내 {#ai-patterns}

어떤 제품을 쓸지보다 **무엇을 결정해야 하는지** 먼저 봅니다. 아래 네 가지는 경쟁 제품이나 상호 배타적인 분류가 아닙니다. 예를 들어 문서를 검색하는 에이전트를 배치로 실행하고, 배포 전 같은 평가셋으로 비교할 수 있습니다.

| 결정할 일 | 이 구성이 맞는 경우 | 더 단순한 선택 |
|---|---|---|
| 답변의 근거: RAG | 자주 바뀌는 문서에서 근거를 찾아 답하고 출처를 보여 준다. 검색 결과와 최종 응답은 따로 검사한다. | 이미 주문 번호와 필드가 정해졌다면 DB 조회만으로 충분하다. [AWS: Retrieve와 RetrieveAndGenerate](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-how-retrieval.html) |
| 다음 행동: 고정 워크플로 또는 도구 사용 에이전트 | 단계가 정해졌으면 코드가 호출 순서를 정한다. 질문과 직전 도구 결과에 따라 경로가 달라지면 모델이 다음 행동을 제안하고 앱이 허용 범위와 종료를 통제한다. | 상담 버튼 두 개로 모든 요청을 처리할 수 있다면 에이전트를 둘 이유가 없다. [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) · [AWS: 도구 실행 주체](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html) |
| 결과 전달: 온라인 또는 배치 추론 | 지금 답을 기다리는 요청은 온라인, 밤새 들어온 문의처럼 나중에 받아도 되는 독립 레코드는 배치가 맞다. 행 번호가 아니라 요청 ID로 결과를 연결한다. | 몇 건의 대화형 요청을 위해 야간 배치를 추가하지 않는다. [SageMaker Batch Transform](https://docs.aws.amazon.com/sagemaker/latest/dg/batch-transform.html) · [OpenAI Batch API](https://platform.openai.com/docs/guides/batch) |
| 변경 승인: 오프라인 회귀 평가 | 모델·문서·프롬프트 변경이 기존 업무 사례를 망가뜨리지 않았는지 같은 정답셋에서 비교한다. 이는 요청 처리 방식이 아니라 위 세 방식에 공통인 배포 판단이다. | HTTP 200 또는 JSON 규격 통과만으로 업무 정답까지 맞았다고 보지 않는다. [OpenAI: Evaluation best practices](https://platform.openai.com/docs/guides/evaluation-best-practices) · [Anthropic: 결과 상태를 평가하는 법](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) |

**동향을 읽은 범위:** 공급사 지침뿐 아니라 [Anthropic의 실제 다중 에이전트 리서치 시스템 사례](https://www.anthropic.com/engineering/multi-agent-research-system)도 대조했습니다. 해당 팀은 병렬로 나눌 수 있는 열린 조사 문제에서 다중 에이전트를 사용했고, 토큰 비용과 조정 부담을 함께 보고했습니다. 이를 모든 상담에 필요한 기본 구성으로 해석하지 않았습니다. 이 목록은 공개 설계 문서·운영 사례를 기준으로 고른 교육용 분류이지 시장 점유율이나 도입 순위가 아닙니다. 확인일: 2026-12-11.

| 판단 기준 | 실습 |
|---|---|
| 지식 근거 | [49 · RAG: 정책 문서가 바뀌면 답과 출처도 바뀔까?]({{< relref "lab-49-grounded-rag.md" >}}) |
| 실행 제어 | [50 · 읽기 전용 에이전트: 재고와 영업시간 중 어느 도구를 부를까?]({{< relref "lab-50-readonly-agent.md" >}}) |
| 추론 제공 방식 | [51 · 배치 추론: 밤새 들어온 리뷰와 결과를 요청 ID로 맞추기]({{< relref "lab-51-batch-inference.md" >}}) |
| 품질·배포 판단 | [52 · AI 배포 전 평가: 정상 응답을 내는 잘못된 변경 막기]({{< relref "lab-52-ai-release-eval.md" >}}) |

## 소셜 글에서 찾은 설계 질문 {#field-patterns}

공개 글은 질문을 찾는 데 썼습니다. 아래 답은 인기 순위가 아니라 공식 문서와 격리 환경에서 직접 대조한 결과입니다. 각 실습에는 글의 링크, 반대 사례, 재현 코드, 호출 직전 한국 시각이 찍힌 기록이 있습니다.

| 판단할 문제 | 실습 |
|---|---|
| 장치의 상태 동기화 | [53 · IoT 섀도: 서버에서 바꾼 수집 주기를 장치도 적용했을까?]({{< relref "lab-53-iot-shadow.md" >}}) |
| 데이터 품질 격리 | [54 · 데이터 품질: 잘못된 주문 한 줄 때문에 전부 버려야 할까?]({{< relref "lab-54-lake-quarantine.md" >}}) |
| 공유 파일 갱신 | [55 · S3 조건부 쓰기: 공유 파일에서 다른 편집자의 변경 지키기]({{< relref "lab-55-s3-conditional-write.md" >}}) |

## AWS 공식 아키텍처 사례 실습 {#aws-practices}

2026-12-11 기준, [AWS Well-Architected 개정 안내](https://aws.amazon.com/blogs/architecture/announcing-updates-to-the-aws-well-architected-framework-3/)가 구분하는 조직 기반(Cloud Foundations)과 개별 워크로드(Cloud Workloads) 중 후자를 다룹니다. 각 편은 최근 AWS 기술 블로그에서 특정 설계 결정을 골라 검증합니다. 원문 게시일과 축소한 범위는 본문에 표시했습니다.

| 판단할 문제 | 실습 |
|---|---|
| 여러 시스템을 거친 실패 주문 조사 | [56 · 실패 큐에 들어간 주문의 원문과 사유 찾기]({{< relref "lab-56-order-error-trail.md" >}}) |
| 원본 삭제를 검색 색인에 반영 | [57 · 삭제한 문서가 벡터 검색에 남지 않게 하기]({{< relref "lab-57-vector-delete.md" >}}) |
| 외부 처리에 원래 식별자가 필요 없는 경우 | [58 · AI에 넘길 요청에서 고객 식별자 분리하기]({{< relref "lab-58-tokenized-handoff.md" >}}) |

## Solutions Architect – Associate 시험형 실습 {#saa}

Professional을 준비한다면 [SAP-C03 시험 가이드와 영역별 시나리오 15문항]({{< relref "labs/sap-c03.md" >}})을 풀어 보세요. 아래는 별도 시험인 SAA-C03 자료입니다.

[AWS Certified Solutions Architect – Associate 공식 가이드](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/solutions-architect-associate-03.html)와 [전체 과제 목록(PDF)](https://docs.aws.amazon.com/pdfs/aws-certification/latest/solutions-architect-associate-03/solutions-architect-associate-03.pdf) 기준입니다. 채점 영역은 보안 30%, 복원력 26%, 성능 24%, 비용 20%입니다. 이는 **시험 점수의 비중**이지 아래 실습의 출제 확률이나 편수 비율이 아닙니다. 실제 시험 문항을 복원하지 않았습니다. Professional(SAP) 과정과 구분합니다.

**이용 순서:** 먼저 조건을 읽고 후보를 고른 뒤, 실습의 결과에서 그 선택과 다른 선택을 가르는 관측값을 찾아보세요. VPC 연결 설정, 데이터 경로에서 읽은 값, 실제 AWS에서만 측정할 수 있는 비용·장애조치는 다른 증거입니다.

### 기존 실습으로 푸는 설계 질문

이 표는 이미 실행해 게시한 실습을 다시 찾는 경로입니다. 이번에 새로 실행한 문제는 아래 표로 구분했습니다. 과제 번호는 학습용 분류이며 AWS가 개별 문제에 붙인 번호가 아닙니다.

| 구분 | 과제 | 먼저 판단할 조건 | 실습에서 대조할 것 |
|---|---|---|---|
| 보안 | 1.1 | 조회 담당자에게 삭제 권한까지 필요한가? | [12 · 같은 객체 GET 허용·DELETE 거절 후 원문 재조회]({{< relref "lab-12-iam-readonly.md#result" >}}) |
| 보안 | 1.1 | 외부 사용자가 서버를 거치지 않고 한 객체를 업로드하려면? | [17 · URL 발행 직후 객체 없음 → 실제 PUT 후 바이트 일치]({{< relref "lab-17-direct-upload.md#result" >}}) |
| 보안 | 1.2 | 후보 시크릿 검증과 운영판 교체를 분리하려면? | [18 · 후보 읽기와 기본 읽기의 버전 차이]({{< relref "lab-18-secret-promotion.md#result" >}}) |
| 보안 | 1.3 | 다른 업무 문맥으로 가져간 암호문을 복호화할 수 있는가? | [38 · 같은 암호문을 서로 다른 KMS 암호화 문맥으로 열기]({{< relref "lab-38-context-ciphertext.md#result" >}}) |
| 보안 | 1.3 | 특정 객체 버전만 지우지 못하게 하려면? | [39 · 법적 보존 중 삭제 거절 → 명시적 해제 뒤 삭제]({{< relref "lab-39-version-legal-hold.md#result" >}}) |
| 보안 | 1.3 | 외부 요청에 고객 원래 식별자가 필요한가? | [58 · 수신 큐의 허용 필드와 내부 매핑 비교]({{< relref "lab-58-tokenized-handoff.md#result" >}}) |
| 복원력 | 2.1 | 한 주문을 서로 다른 두 소비자가 모두 받아야 한다면? | [5 · 단일 작업 큐 경쟁 대신 SNS 발행 ID를 두 구독 큐에서 확인]({{< relref "lab-05-sns-sqs.md#result" >}}) |
| 복원력 | 2.1 | 완료 이벤트만 전달하려면? | [6 · 서로 다른 두 이벤트를 넣고 목적지 유형 읽기]({{< relref "lab-06-eventbridge.md#result" >}}) |
| 복원력 | 2.1 | 같은 업무가 두 번 배달되어도 한 번만 저장하려면? | [13 · 서로 다른 메시지 ID 두 개에 조건부 쓰기 한 번만 성공]({{< relref "lab-13-idempotent-worker.md#result" >}}) |
| 복원력 | 2.1 | 검수 대상만 다음 큐에 넘기려면? | [14 · 두 실행 모두 성공하지만 검수 분기만 큐에 도착]({{< relref "lab-14-review-workflow.md#result" >}}) |
| 복원력 | 2.1 | 상태 저장 실패에도 이벤트가 먼저 나가면 안 된다면? | [23 · 트랜잭션 실패 시 이벤트 부재, 성공 후에만 릴레이]({{< relref "lab-23-transactional-outbox.md#result" >}}) |
| 복원력 | 2.1 | 큰 본문을 여러 작업자가 읽되 큐에는 작은 메시지만 남기려면? | [24 · 큐 포인터로 S3 원본 851968바이트 조회]({{< relref "lab-24-claim-check.md#result" >}}) |
| 복원력 | 2.1 | 대량 내보내기가 미리보기 작업을 막지 않으려면? | [26 · 다른 작업 큐를 비우기 전 미리보기 처리]({{< relref "lab-26-worker-bulkhead.md#result" >}}) |
| 복원력 | 2.1 | 같은 앨범의 편집 순서를 보존하되 앨범 간 순서는 필요 없다면? | [33 · FIFO 그룹별 순서와 중복 제거 범위]({{< relref "lab-33-fifo-groups.md#result" >}}) |
| 복원력 | 2.1 | 한 작업자가 멈춘 뒤 다른 작업자가 메시지를 이어받으려면? | [34 · 가시성 임대 만료 후 같은 작업이 다른 수신 핸들로 도착]({{< relref "lab-34-visibility-lease.md#result" >}}) |
| 복원력 | 2.1 | 같은 본문을 가진 발행을 속성으로 분배하려면? | [35 · 발행 ID로 전체 구독과 필터 구독의 수신 집합 대조]({{< relref "lab-35-subscription-filter.md#result" >}}) |
| 복원력 | 2.1 | 병렬 변환이 모두 성공했을 때만 결과를 내보내려면? | [37 · 실패 실행에는 알림 없음, 성공 실행에는 집계 한 건]({{< relref "lab-37-parallel-publish.md#result" >}}) |
| 복원력 | 2.1 | 워커가 교체될 때마다 소비자 설정을 수정해야 하나? | [42 · 같은 서비스 이름을 조회해 등록·해제 전후의 멤버 비교]({{< relref "lab-42-service-discovery.md#result" >}}) |
| 복원력 | 2.1 | 동기 요청 시간보다 작업이 오래 걸리면? | [44 · 접수 시점과 같은 작업 ID의 최종 결과 분리]({{< relref "lab-44-async-job.md#result" >}}) |
| 복원력 | 2.1 | 주문 일부만 실패하면 성공한 다른 주문까지 되돌려야 하나? | [45 · 실패 예약만 보상, 중복 보상은 조건부 거절]({{< relref "lab-45-saga-compensation.md#result" >}}) |
| 복원력 | 2.2 | 기존 운영 테이블을 덮지 않고 이전 시점 데이터를 꺼내려면? | [20 · 복구 테이블과 원본에서 삭제 전·후 키를 각각 읽기]({{< relref "lab-20-restore-drill.md#result" >}}) |
| 복원력 | 2.2 | 카나리 전환을 되돌렸다는 근거는 무엇인가? | [22 · Route 53 가중치와 대상·TTL 원복 확인. 트래픽 비율 실측은 아님]({{< relref "lab-22-dns-canary.md#result" >}}) |
| 복원력 | 2.2 | 버전 관리 버킷에서 실수로 삭제한 파일을 되살리려면? | [29 · 삭제 마커 제거 전후의 기본 읽기와 같은 버전 ID]({{< relref "lab-29-delete-marker.md#result" >}}) |
| 복원력 | 2.2 | 스택 변경 계획만 보아도 기존 메시지 보존을 보장할 수 있나? | [40 · 변경 전 발행·변경 후 수신한 메시지 ID와 본문 대조]({{< relref "lab-40-changeset-preview.md#result" >}}) |
| 복원력 | 2.2 | 실패한 주문을 격리한 뒤 원인과 원문은 어디서 찾나? | [56 · DLQ 주문 ID → 오류 행 → S3 원문의 바이트 일치]({{< relref "lab-56-order-error-trail.md#result" >}}) |
| 성능 | 3.1 | 대용량 업로드에서 전송 순서와 조립 순서가 다르면? | [28 · 멀티파트 조립 결과와 중단된 키 부재]({{< relref "lab-28-multipart-commit.md#result" >}}) |
| 성능 | 3.1 | 대용량 파일 중 필요한 구간만 읽으려면? | [32 · Range 응답 206과 반환된 8바이트 대조]({{< relref "lab-32-byte-range.md#result" >}}) |
| 성능 | 3.3 | 동시 편집 중 나중 쓰기가 앞선 변경을 덮으면 안 된다면? | [25 · 오래된 리비전 거절 후 병합해 다시 쓰기]({{< relref "lab-25-optimistic-lock.md#result" >}}) |
| 성능 | 3.3 | 전체 테이블 대신 검수 대기 항목만 조회하려면? | [30 · 희소 보조 인덱스에서 빠져도 원본 행은 남음]({{< relref "lab-30-sparse-review-index.md#result" >}}) |
| 성능 | 3.3 | 같은 시각의 레코드가 페이지 경계 양쪽에 있으면? | [46 · 시간 단독 커서의 누락과 전체 키로 재개한 결과 비교]({{< relref "lab-46-timeline-cursor.md#result" >}}) |
| 성능 | 3.5 | 수집 요청이 성공하면 S3에서 즉시 읽을 수 있나? | [15 · Firehose 접수와 GZIP 객체 도착을 분리해 세 행 대조]({{< relref "lab-15-firehose-archive.md#result" >}}) |
| 성능 | 3.5 | 스트림 재시작 때 마지막 처리 기록부터 읽어야 하나, 다음부터인가? | [21 · 체크포인트 직전·이후가 아니라 AT와 AFTER의 실제 첫 기록 비교]({{< relref "lab-21-stream-checkpoint.md#result" >}}) |
| 성능 | 3.5 | 오류 한 줄 때문에 정상 자료도 버려야 하나? | [54 · 원본 보존, 정상 2행·오류 1행 분리 후 합계 대조]({{< relref "lab-54-lake-quarantine.md#result" >}}) |
| 비용 | 4.1 | 같은 바이트가 다른 이름으로 반복될 때 저장 중복을 피하려면? | [27 · 세 입력 → 내용 해시 키 두 개, 두 원문 재조회. 청구액은 미측정]({{< relref "lab-27-content-addressed.md#result" >}}) |

### 새로 실행한 시험형 문제

| 판단할 문제 | 선택지·해설·코드·실행 기록 |
|---|---|
| 4.4 · NAT 없이 S3에 접근할 두 서브넷의 경로 | [59 · NAT 없이 S3에 접근할 두 서브넷의 경로]({{< relref "lab-59-s3-gateway-route.md" >}}) |
| 4.1 · 오래된 보고서만 저비용 스토리지로 옮기는 규칙 | [60 · 오래된 보고서만 저비용 스토리지로 옮기는 규칙]({{< relref "lab-60-s3-lifecycle-tiers.md" >}}) |
| 3.3 · 같은 주문 세 건을 Query와 Scan으로 읽기 | [61 · 같은 주문 세 건을 Query와 Scan으로 읽기]({{< relref "lab-61-query-vs-scan.md" >}}) |
| 1.2 · 주소가 바뀌는 앱만 DB 포트에 허용하기 | [62 · 주소가 바뀌는 앱만 DB 포트에 허용하기]({{< relref "lab-62-tier-security-groups.md" >}}) |
| 2.1 · 같은 호스트와 포트에서 경로별로 서비스 나누기 | [63 · 같은 주소에서 교정본 요청만 다른 서버로 보내기]({{< relref "lab-63-alb-path-rule.md" >}}) |
| 2.2 · 두 AZ 배치 후보와 현재 용량 구분하기 | [64 · 두 AZ에 배포를 준비하되 인스턴스는 아직 띄우지 않기]({{< relref "lab-64-asg-zero-capacity.md" >}}) |
| 2.2 · RDS 배치 후보가 한 VPC의 두 AZ를 포함하는지 확인하기 | [65 · RDS용 서브넷 두 개가 정말 두 AZ에 걸쳐 있을까?]({{< relref "lab-65-rds-subnet-coverage.md" >}}) |
| 3.1 · 공유 파일 시스템 하나에 AZ별 진입점 두기 | [66 · 두 AZ의 편집기가 같은 파일을 열 때 필요한 마운트 대상]({{< relref "lab-66-efs-zonal-mount-targets.md" >}}) |
| 4.3 · 들쑥날쑥한 주문량에 맞춰 DynamoDB 처리 모드 바꾸기 | [67 · 들쑥날쑥한 주문량에 맞춰 DynamoDB 처리 모드 바꾸기]({{< relref "lab-67-ddb-capacity-mode.md" >}}) |
| 4.3 · Athena 쿼리 한 건의 스캔 상한 설정하기 | [68 · Athena 쿼리 한 건의 스캔 상한 설정하기]({{< relref "lab-68-athena-scan-cap.md" >}}) |
| 4.1 · 객체 목록에 보이지 않는 미완료 업로드 정리 | [69 · 객체 목록에 보이지 않는 미완료 업로드 정리]({{< relref "lab-69-unfinished-parts.md" >}}) |
| 3.1 · 용량을 늘리지 않고 EBS gp3의 성능 설정 바꾸기 | [70 · 용량을 늘리지 않고 EBS gp3의 성능 설정 바꾸기]({{< relref "lab-70-gp3-performance.md" >}}) |
| 3.4 · CloudFront 캐시 키에서 추적값만 제외하기 | [71 · CloudFront 캐시 키에서 추적값만 제외하기]({{< relref "lab-71-cdn-cache-key.md" >}}) |
| 4.2 · 중단 가능한 배치만 EC2 Spot으로 분리하기 | [72 · 중단 가능한 배치만 EC2 Spot으로 분리하기]({{< relref "lab-72-spot-launch-template.md" >}}) |
| 2.2 · 보고서 접두사에만 같은 리전 S3 복제 설정하기 | [73 · 보고서 접두사에만 같은 리전 S3 복제 설정하기]({{< relref "lab-73-s3-replication-scope.md" >}}) |

## 대표 실무 아키텍처 통합 실습 {#capstones}

하나의 주문이나 데이터 배치를 처음부터 끝까지 따라갑니다. 각 편에서 AWS 구성도와 실제로 실행한 로컬 경로, 성공·실패 판정, 원본 로그를 함께 보세요.

| 사례 | 따라갈 흐름 |
|---|---|
| 고가용성 웹·커머스 | [74 · 캐시를 거친 주문과 DB 장애 중 재시도]({{< relref "lab-74-ha-checkout.md" >}}) |
| 이벤트 기반 서버리스 | [75 · S3 주문에서 SQS 자동 소비·영수증·실패 재처리까지]({{< relref "lab-75-serverless-orders.md" >}}) |
| 데이터 분석·BI | [76 · 주문 원본에서 지역별 매출 대시보드까지]({{< relref "lab-76-lake-to-dashboard.md" >}}) |
