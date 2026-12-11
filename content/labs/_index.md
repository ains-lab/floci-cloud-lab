---
title: 실습
description: Floci에서 직접 실행한 실습을 순서대로 모았습니다. 각 문서에서 따라 할 절차와 실제 실행 결과를 확인하세요.
weight: 6
url: /labs/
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
