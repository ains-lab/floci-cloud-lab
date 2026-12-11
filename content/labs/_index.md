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
