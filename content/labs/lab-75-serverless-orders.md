---
title: "실습 75 · 이벤트 기반 주문: 자동 소비부터 중복 방지와 실패 큐 재처리까지"
description: "원본 주문 네 파일을 S3에 올립니다. 함수 호출 없이 SQS 매핑이 영수증을 쓰는지, 보류 주문을 다시 보냈을 때 중복 없이 끝나는지 확인합니다."
weight: 75
url: /lab-75-serverless-orders.html
---

원본 주문 네 파일을 S3에 올립니다. 함수 호출 없이 SQS 매핑이 영수증을 쓰는지, 보류 주문을 다시 보냈을 때 중복 없이 끝나는지 확인합니다.

![S3 주문 알림, SQS 적체, Lambda 자동 소비, 영수증 조건부 쓰기, DLQ 재처리 후 주문 ID 대조](labs/series/75-serverless-orders.svg)

## 주문 파일에서 영수증까지 {#flow}

생산자는 주문 JSON을 S3 `inbox/`에 한 번 올리고 끝납니다. 버킷이 SQS에 보내는 것은 주문 자체가 아니라 **버킷과 객체 키를 담은 알림**입니다. 큐에 붙인 Floci Lambda 이벤트 소스 매핑이 알림을 자동으로 읽고 함수에 전달합니다. [2번 썸네일 실습]({{< relref "lab-02-thumbnail.md#verify" >}})과 달리 이 실습 스크립트는 원본 큐를 읽거나 `Invoke`를 호출하지 않습니다.

| 추적 지점 | 관찰할 값 | 설계 이유 |
|---|---|---|
| S3 원본 → SQS | `one.json`과 `one-copy.json`은 서로 다른 객체이지만 주문 ID는 모두 `O-1` | 객체 키나 SQS 메시지 ID만으로는 업무 중복을 막지 못합니다. |
| SQS → Lambda | 매핑 생성 전에는 메시지가 쌓이고 영수증이 없습니다. 생성 후 배치 크기 1로 자동 소비합니다. | 생산자와 작업자의 속도가 달라도 접수와 완료를 따로 확인할 수 있습니다. |
| Lambda → S3 | 함수가 원본 주문을 다시 읽고 `receipts/O-1.json`에 `If-None-Match: *`로 씁니다. 이미 있으면 본문을 대조합니다. | 같은 ID·같은 내용은 중복으로 기록합니다. 같은 ID·다른 내용은 성공 처리하지 않습니다. 감사 기록에는 원본 키와 소비한 메시지 ID를 함께 남깁니다. |
| 실패 → DLQ → 복구 | `O-3`은 승인 표시가 없어 실패합니다. 소스 큐의 재수신 한도를 넘으면 DLQ로 이동하며 그때까지 영수증은 없습니다. | 실패 알림의 원본 키를 확인하고 승인 표시를 만든 뒤 원래 큐로 redrive합니다. 생산자가 새 주문을 업로드하지 않습니다. |

**판정 방법:** 정상 두 주문과 업무 중복 한 건이 처리된 시간과, 보류 주문이 DLQ에 도착해 원본 큐가 비게 된 시간을 구분합니다. 원본 큐가 비었다고 네 주문이 모두 성공한 것은 아닙니다. 재처리 후에는 영수증에서 ID뿐 아니라 수량까지 다시 읽고, 두 큐의 대기·처리 중 메시지가 모두 0인지 확인합니다. 결과 접두사에는 알림을 걸지 않아 영수증이 함수를 재호출하지 않습니다.

## AWS에서 적용할 때 {#aws}

1. 같은 리전에 S3 버킷과 표준 SQS 큐·DLQ를 준비합니다. 큐의 리소스 정책에는 원본 버킷 ARN·계정 조건을 주어 S3의 `sqs:SendMessage`만 허용합니다. 알림 필터는 `inbox/`로 제한합니다. [S3 목적지 정책](https://docs.aws.amazon.com/AmazonS3/latest/userguide/grant-destinations-permissions-to-s3.html)
2. 함수 역할에는 해당 큐를 읽고 확인 처리할 권한, 허용된 접두사의 원본 읽기·결과 쓰기를 부여합니다. SQS 이벤트 소스 매핑을 연결합니다. 실제 AWS에서는 메시지 가시성 시간을 **함수 제한 시간의 최소 6배 + 배치 창**으로 계획합니다. 큰 배치에서 개별 실패만 재시도하려면 부분 배치 응답을 사용합니다. [AWS의 매핑 설정](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-configure.html)
3. 적체를 볼 때 메시지 수와 가장 오래된 메시지의 나이, 함수 오류·동시 실행 수, DLQ 증가량을 함께 봅니다. 필요한 처리량은 다운스트림의 지속 쓰기 용량과 맞춥니다. 큐는 무한 보호 장치가 아닙니다. [Lambda와 SQS의 재전달 동작](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html)

**측정의 경계:** 데이터 경로는 별도 VM 안의 Floci 2.6.0 S3·SQS·Lambda API와 실제 함수 프로세스입니다. 로컬 매핑의 자동 소비를 확인하지만 AWS의 동시 실행 증가율, 청구액, 운영 처리량은 측정하지 않습니다. 가시성 시간과 DLQ 임계값은 짧은 재현을 위한 값입니다. 실행 종료 뒤 버킷, 두 큐, 매핑, 함수, 역할의 부재를 검사하고 VM을 폐기합니다.

## 직접 따라 하기 {#run}

[실습 2의 일회용 Linux VM 준비 절차]({{< relref "lab-02-thumbnail.md#run" >}}) 1~2단계로 Floci 2.6.0 프로세스 실행기를 시작합니다. **공유 클러스터나 호스트 계정에서 실행하지 않습니다.** 네트워크를 끊기 전에 [구성·검증 코드](labs/series/75-serverless-orders.py), [함수 코드](labs/series/75-worker.py), [공통 파일](labs/series/floci_lab.py)을 VM의 같은 폴더에 넣으세요. VM에 AWS 프로필이나 호스트 디렉터리를 연결하지 않습니다.

VM의 두 번째 터미널에서 준비한 가상환경을 활성화한 뒤 실행합니다. 실패 알림은 40초 가시성 시간이 지나야 다시 소비할 수 있습니다.

```bash
cd "$HOME/photo-lab" && . .venv/bin/activate
python3 -u 75-serverless-orders.py
```

이번 실행에서 소비 전 대기 건수는 5였습니다. 주문 파일 4개와 별개로 알림 대상을 구성할 때의 S3 테스트 이벤트도 들어올 수 있습니다. 주문 수는 큐의 근사치가 아니라 원본 키와 영수증 ID로 확인합니다.

## 실제 호출과 결과 {#result}

[호출 전 한국 시각을 포함한 전체 실행 기록](labs/series/75-serverless-orders.txt)입니다. 아래는 같은 실행의 판정 줄입니다. 실행별 이름과 시간은 달라집니다.

```text
GUEST_INTERFACES lo
[2026-12-12 03:57:48 KST] GET /_floci/health
RESULT: before mapping visible/in-flight = (5, 0) ; receipts = 0
RESULT: SQS mapping -> Lambda -> S3: [('inbox/one.json', 'O-1', 'created'), ('inbox/one-copy.json', 'O-1', 'duplicate'), ('inbox/two.json', 'O-2', 'created')]
RESULT: three normal notifications processed in 7.26s; source drained incl. DLQ transfer in 90.25s; O-3 receipt absent
RESULT: O-3 redriven; final order IDs O-1,O-2,O-3; qty sum = 6 ; source/DLQ visible/in-flight = 0/0
PASS: four source objects, four audit objects, three unique receipts; no driver Invoke or source ReceiveMessage
CLEAN: bucket, queues, mapping, function and role absent
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/75-serverless-orders.py" "실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "로컬 클라이언트와 한국 시각 기록" >}}

{{< lab-script "series/75-worker.py" "실제로 호출된 주문 처리 함수와 런타임" >}}
