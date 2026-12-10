---
title: Floci로 어디까지 AWS를 실습할 수 있을까?
linkTitle: AWS 실습 범위
description: S3 버킷·SQS 큐·DynamoDB 테이블 등 서비스별 실습 대상을 찾고, 여덟 가지 학습 목표별로 확인된 동작과 다음 실습을 구별합니다.
weight: 4
---

**지금 시작하기 좋은 실습은 ‘S3에 사진 한 장을 올리면 SQS에 그 사진의 이름이 도착하는가?’입니다.** 파일을 올리고 다시 읽는 일, 큐 목록을 조회하는 일은 이미 확인했습니다. [첫 실습]({{< relref "lab-01-s3-sqs.md#event" >}})에서는 큐로 전달된 객체 생성 알림의 버킷과 키까지 대조했습니다. Lambda나 실제 AWS 계정 없이도 이 차이를 배울 수 있습니다.[^2][^10]

기준은 `aws-lab`에 설치한 **Floci 2.6.0**입니다. [설치 기록]({{< relref "install.md#connect" >}})에는 한국 시각과 실제 출력이 있고, 이 문서에는 **실습 계획과 통과 기준**이 있습니다. 클러스터에서 실행한 항목과 별도 VM에서 확인한 항목을 구별합니다.

## 이 표를 읽는 두 가지 기준

1. **어떤 일을 배우는가?** AWS 상품이 아니라 **확인하려는 동작 하나**를 분류합니다. 앱의 요청을 처리하는 일은 *연결·실행·데이터·조정*, 그 앱을 운영하는 일은 *구성·변경, 신원·권한, 관측·복구, 비용·거버넌스*로 나눕니다. 같은 S3라도 파일을 읽으면 ‘데이터’, 읽기 권한을 거부하면 ‘신원·권한’입니다. 복합 실습은 이 단위로 쪼갭니다.
2. **이 환경에서 어디까지 판단할 수 있는가?** 아래 네 표시는 서비스 전체가 아니라 **각 행에 적힌 동작**에 붙습니다. 모든 AWS 상품을 나열한 목록은 아닙니다. 다른 서비스를 검토할 때도 [2.6.0 공식 API 목록](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/index.md)에서 해당 호출을 먼저 찾습니다. 목록에 있다는 이유만으로 실행 성공을 가정하지 않습니다.[^1]

| 표시 | 판단 기준 |
|---|---|
| **확인됨** | 표시된 환경에서 실행한 명령과 결과가 남아 있습니다. |
| **실습 후보** | 해당 버전 문서가 지원하며 현재 설정에서 시도할 수 있지만, 이 설치에서 성공을 확인하지 않았습니다. |
| **조건부** | 지금 설정만으로는 목표를 확인할 수 없습니다. 필요한 권한·실행기·엔진을 따로 준비해야 합니다. |
| **범위 밖** | 실제 AWS의 청구·성능·장애 보장처럼 에뮬레이터 결과로 판단할 수 없는 목표입니다. |

## AWS 서비스별 실습 대상 {#service-catalog}

아래 표는 처음 고르기 좋은 **대표 서비스 13개**입니다. 다른 서비스를 찾는다면 [Floci 2.6.0 서비스·API 146개 전체 목록]({{< relref "aws-service-catalog.md" >}})에서 역할별 분류와 대표 호출을 확인하세요.

**파일 한 장을 저장하려면 S3 버킷**, **그 파일을 처리할 일을 넘기려면 SQS 큐**, **사진별 처리 상태를 찾으려면 DynamoDB 테이블**부터 보세요. 아래의 서비스 이름은 AWS 공식 한국어 소개로 연결됩니다. 실습 장소는 AWS 계정이 아니라 로컬 Floci입니다. `PutObject` 같은 표기는 복사할 셸 명령이 아니라 해당 작업의 API 이름입니다.

### 현재 구성에서 시작할 대상

| AWS 서비스 | 실습할 자원 | 해 볼 일과 확인할 결과 |
|---|---|---|
| [Amazon S3](https://aws.amazon.com/ko/s3/) · 객체 저장 | 버킷 안의 객체 `hello.txt` | **확인됨.** `PutObject`로 올리고 `GetObject`로 내려받은 12바이트 파일이 원본과 일치했습니다. 객체와 버킷도 정리했습니다. [실제 명령·출력]({{< relref "install.md" >}})[^2] |
| [Amazon SQS](https://aws.amazon.com/ko/sqs/) · 작업 대기열 | 표준 큐, 메시지 | **확인됨:** 큐 목록 조회와 S3 업로드 알림 수신·삭제. **확인됨:** 직접 보낸 사진 ID의 수신·삭제([실습 5]({{< relref "lab-05-sns-sqs.md#result" >}})). [S3 알림으로 연결하기](#first-lab)[^10] |
| [Amazon DynamoDB](https://aws.amazon.com/ko/dynamodb/) · 키 기반 저장 | 사진 ID를 키로 쓰는 테이블과 항목 | **확인됨:** 같은 사진 ID가 `queued`에서 `ready`로 바뀌었습니다. [실습 4]({{< relref "lab-04-dynamodb.md#result" >}})[^11] |
| [Amazon SNS](https://aws.amazon.com/ko/sns/) · 여러 구독자에게 알림 | 토픽 하나와 SQS 큐 구독 두 개 | **확인됨:** 한 번 발행한 사진 ID와 SNS 메시지 ID가 두 큐 각각에 도착했습니다([실습 5]({{< relref "lab-05-sns-sqs.md#result" >}})). 한 큐의 작업을 나눠 처리하는 SQS와 비교할 수 있습니다.[^14] |
| [Amazon EventBridge](https://aws.amazon.com/ko/eventbridge/) · 조건에 따라 이벤트 전달 | 이벤트 버스, 규칙, 대상 SQS 큐 | **확인됨:** 두 이벤트가 접수됐고 대상 큐에서는 사진 이벤트만 관찰했습니다([실습 6]({{< relref "lab-06-eventbridge.md#result" >}})).[^15] |
| [Amazon API Gateway](https://aws.amazon.com/ko/api-gateway/) · HTTP 진입점 | REST API 경로 `GET /photos`, 모의 응답(`MOCK`) | **확인됨:** `GET /photos`를 배포한 뒤 HTTP 200과 설정한 JSON을 받았습니다([실습 7]({{< relref "lab-07-api-gateway.md#result" >}})).[^12] |
| [AWS Systems Manager](https://aws.amazon.com/ko/systems-manager/) · 설정 보관 | Parameter Store의 문자열 `/lab/photos/max-width` | **확인됨:** 임시 경로에 너비 `320`을 저장하고 같은 값을 다시 읽었습니다([실습 8]({{< relref "lab-08-settings-logs.md#result" >}})). 실제 비밀 값은 쓰지 않습니다.[^16] |
| [Amazon CloudWatch](https://aws.amazon.com/ko/cloudwatch/) · 로그 조회 | 로그 그룹, 로그 스트림, 로그 이벤트 | **확인됨:** 직접 남긴 두 로그 중 요청 ID가 맞는 한 건을 찾았습니다([실습 8]({{< relref "lab-08-settings-logs.md#result" >}})). 앱 로그가 자동 수집됐다는 뜻은 아닙니다.[^9] |
| [AWS CloudFormation](https://aws.amazon.com/ko/cloudformation/) · 자원 구성 자동화 | `AWS::SQS::Queue` 하나를 선언한 스택 | **확인됨:** 스택이 만든 큐를 SQS에서 조회하고 스택 삭제 후 큐가 없음을 확인했습니다([실습 9]({{< relref "lab-09-cloudformation.md#result" >}})).[^5] |

### 추가 조건이 있는 대상

| AWS 서비스 | 실습할 자원과 목표 | 지금 할 수 있는 일과 경계 |
|---|---|---|
| [AWS Lambda](https://aws.amazon.com/ko/lambda/) | 함수 · 사진을 축소해 새 S3 객체로 저장 | **조건부.** 함수 코드가 실제로 돌려면 실행기가 필요합니다. 현재는 Docker 데몬이 없고, Kubernetes 실행기를 쓰려면 함수 Pod 권한과 통신 허용이 필요합니다.[^3] **별도 VM에서 확인됨:** [실습 2 · 썸네일 생성]({{< relref "lab-02-thumbnail.md#result" >}}). |
| [AWS IAM](https://aws.amazon.com/ko/iam/) | 사용자·정책 · 읽기 전용 사용자의 객체 삭제 거부 | **별도 VM에서 확인됨:** 읽기가 허용된 사용자의 삭제는 거부됐고 관리자가 원본을 다시 읽었습니다([실습 12]({{< relref "lab-12-iam-readonly.md#result" >}})). 공유 클러스터의 정책 집행은 바꾸지 않았습니다.[^4] [실습 3 · 권한 거부와 재처리]({{< relref "lab-03-retry.md#result" >}})에서 확인한 것은 삭제가 아니라 함수의 **읽기 거부**입니다. |
| [Amazon EC2](https://aws.amazon.com/ko/ec2/) | 인스턴스 · 목록 조회와 게스트 프로그램 실행 | `DescribeInstances`에 실습 이름 필터를 걸어 빈 결과를 확인했습니다([실습 11]({{< relref "lab-11-api-boundaries.md#result" >}})). `RunInstances`로 게스트를 띄우는 것은 Docker 데몬이 필요한 **조건부** 실습입니다.[^17][^3] |
| [Amazon RDS](https://aws.amazon.com/ko/rds/) | DB 인스턴스 · 상태 조회와 SQL 접속 | `DescribeDBInstances`에 실습 식별자 필터를 걸어 빈 결과를 확인했습니다([실습 11]({{< relref "lab-11-api-boundaries.md#result" >}})). DB 엔진을 띄우고 접속해 `SELECT 1`을 실행하는 것은 **조건부**입니다. 목록 응답만으로 SQL 접속까지 된 것은 아닙니다.[^13][^3] |

## 앱이 요청을 처리하는 일

| 역할과 질문 | 해 볼 실습 · 현재 상태 | 무엇을 보면 성공인가? |
|---|---|---|
| **연결** · 요청이 어디에 닿았나? | **확인됨:** 로컬 포트 포워딩으로 Floci 접속. **확인됨:** 백엔드 없는 `MOCK` 경로를 배포하고 직접 호출했습니다([실습 7]({{< relref "lab-07-api-gateway.md#result" >}})).[^12] | 전자는 상태 응답 `UP 2.6.0`을 확인했습니다. 후자는 설정 조회가 아니라 배포한 경로를 직접 호출해 지정한 상태 코드를 받아야 합니다. |
| **실행** · 누가 입력을 결과로 바꾸나? | **별도 VM에서 확인됨:** [실습 2 · 썸네일 생성]({{< relref "lab-02-thumbnail.md#result" >}}). 기존 클러스터에는 함수 실행기를 추가하지 않았습니다.[^3] | 함수 등록이나 `Invoke`의 HTTP 성공만으로는 부족합니다. 다른 키로 저장된 결과물을 내려받아 이미지 크기가 실제로 줄었는지 봅니다. |
| **데이터** · 무엇을 저장하고 다시 읽나? | **확인됨:** S3 객체 쓰기·읽기·삭제. **확인됨:** DynamoDB의 같은 사진 ID에서 갱신된 상태 재조회([실습 4]({{< relref "lab-04-dynamodb.md#result" >}})).[^11] | S3는 12바이트 파일의 원본과 내려받은 사본이 일치했습니다. DynamoDB는 같은 키를 다시 읽었을 때 변경한 상태가 나와야 합니다. |
| **조정** · 어떤 일이 다음 일을 깨우나? | **확인됨:** SQS 큐 목록 조회와 S3 객체 생성 → SQS 알림. SNS 토픽의 단일 발행이 두 구독 큐에 각각 도달하는 것도 확인했습니다([실습 5]({{< relref "lab-05-sns-sqs.md#result" >}})).[^1][^2][^10] | S3 알림에서 방금 올린 파일의 버킷과 키를 찾습니다. SNS 실습이라면 **두 큐 각각**에서 같은 실습 식별자를 찾아야 합니다. |

## 그 앱을 운영하는 일

| 역할과 질문 | 해 볼 실습 · 현재 상태 | 무엇을 보면 성공인가? |
|---|---|---|
| **구성·변경** · 같은 구성을 다시 만들 수 있나? | **확인됨:** 템플릿으로 SQS 큐를 만들고 스택과 함께 삭제했습니다([실습 9]({{< relref "lab-09-cloudformation.md#result" >}})).[^5] | `CREATE_COMPLETE`만 보지 않습니다. SQS에서 해당 큐를 조회하고, 스택 삭제 뒤에는 같은 큐가 없어야 합니다. 지원하지 않는 자원도 가짜 ID를 받고 스택이 성공할 수 있습니다.[^5] |
| **신원·권한** · 같은 요청도 호출자에 따라 거부되나? | **별도 VM에서 확인됨:** [실습 3 · 권한 거부와 재처리]({{< relref "lab-03-retry.md#result" >}})에서 관리자는 원본을 읽고 함수는 거부됐습니다. IAM 정책 집행은 기본 꺼짐이고 [설치 설정](install/values.yaml)에서도 켜지 않았습니다.[^4] | 정책을 저장한 것만으로는 부족합니다. 집행을 켠 별도 실습 구성에서 같은 객체를 읽었을 때 한쪽은 본문을, 다른 쪽은 `AccessDenied`를 받아야 합니다. |
| **관측·복구** · 어디서 멈췄고 되살릴 수 있나? | **확인됨:** 직접 남긴 두 로그를 요청 ID로 구분했습니다([실습 8]({{< relref "lab-08-settings-logs.md#result" >}})). 자동 오류 로그 수집은 별도 대상입니다. **별도 VM에서 확인됨:** [실습 3 · 권한 거부와 재처리]({{< relref "lab-03-retry.md#result" >}})에서 실패 큐(DLQ)의 알림을 되돌려 다시 처리했습니다.[^9][^10] | 로그를 직접 기록한 뒤 같은 ID로 검색합니다. 복구 실습은 같은 S3 이벤트 본문이 실패 큐에 들어갔다가 원래 큐에서 다시 처리돼야 끝납니다. |
| **비용·거버넌스** · 누구의 자원이고 무엇을 비용으로 보나? | **확인됨:** 버킷의 소유자 태그와 S3 서비스 단위의 모의 비용(USD)을 각각 조회했습니다([실습 10]({{< relref "lab-10-tags-cost.md#result" >}})). **범위 밖:** 그 숫자로 실제 AWS 청구액 예측하기.[^2][^6] | 태그에는 지정한 소유자가 나와야 합니다. 비용 응답은 Floci의 자원 상태와 내장 가격표로 만든 값임을 구별해 읽습니다.[^6] |

## 이름은 같아도 검증 대상이 다른 경우

| 분야 | 이 환경에서 배울 수 있는 것 | 여기서 입증할 수 없는 것 |
|---|---|---|
| **컴퓨팅·DB** | EC2·RDS의 문서화된 관리 API로 자원 목록이나 설정을 다루는 것과, 그 자원 안에서 프로그램을 실행하는 일의 차이.[^1][^3] | EC2의 게스트 실행, RDS에 접속해 `SELECT`를 수행하는 실습은 **조건부**입니다. 현재 설치에는 해당 컨테이너를 실행할 Docker 데몬이 없습니다. DB 상태 조회가 SQL 성공을 뜻하지 않습니다.[^3][^13] |
| **분석·AI** | **확인됨:** Bedrock Runtime의 `InvokeModel`에서 서로 다른 질문의 고정 응답을 SDK로 읽었습니다([실습 11]({{< relref "lab-11-api-boundaries.md#result" >}})).[^7] | 주어진 데이터로 Athena SQL 결과를 얻는 것은 DuckDB 보조 컨테이너가 필요한 **조건부** 실습입니다. Bedrock의 고정 응답으로 실제 모델의 답변 품질을 평가하는 것은 **범위 밖**입니다.[^7][^8] |
| **운영 환경의 보장** | 로컬 실패를 만들어 재시도와 복구 절차를 확인할 수 있습니다. | 실제 가용 영역 장애 때의 복구 시간, 리전 간 지연, 서비스 한도에서의 처리량, 실제 청구 금액은 **범위 밖**입니다. |

현재는 `ClusterIP`와 로컬 포트 포워딩을 사용하고 일반 Pod 트래픽은 [기본 차단](install/isolation.yaml)합니다. 영구 볼륨이 없어 Pod 교체 뒤 데이터 보존도 전제하지 않습니다. 여기서 Kubernetes 실행기로 Lambda를 다루려면 함수 Pod 실행 권한뿐 아니라 Floci와 함수 간 통신도 별도로 허용해야 합니다. 이 문서를 위해 권한이나 네트워크 정책을 바꾸지는 않았습니다.[^3]

## 첫 실습을 어디서 끝낼까? {#first-lab}

[실습 1 절차·화면·실행 결과]({{< relref "lab-01-s3-sqs.md" >}})에서 아래 세 기준을 모두 확인했습니다.

먼저 같은 실습 리전의 빈 버킷과 표준 큐를 만들고, 버킷에서 그 큐로 `s3:ObjectCreated:Put` 알림을 보내도록 설정합니다. **알림 설정을 마친 뒤** 파일을 올려야 이번 업로드를 관찰할 수 있습니다.[^2]

1. **데이터:** 고유한 키로 사진 한 장을 S3에 올리고, 내려받은 파일이 원본과 같은지 확인합니다.
2. **조정:** 같은 실습의 큐에서 `Records` 안에 **객체 생성 이벤트·버킷 이름·객체 키**가 모두 일치하는 메시지를 찾습니다. 알림 설정 직후 오는 `s3:TestEvent`에는 `Records`가 없습니다. 그 메시지만 받았다면 아직 통과가 아닙니다.[^2]
3. **정리:** 받은 메시지를 처리한 뒤 이번에 만든 객체·버킷·큐만 지웁니다. 실행 직전 시각(KST), 실제 명령, 출력은 [구축 기록]({{< relref "build-log.md" >}})에 남깁니다. 이 세 단계에 Lambda나 IAM 정책 변경은 필요하지 않습니다.

이렇게 하면 **S3 → SQS** 하나만으로 데이터 저장과 서비스 간 전달을 따로 입증할 수 있습니다. [실습 2 · 썸네일 생성]({{< relref "lab-02-thumbnail.md#result" >}})와 [실습 3 · 권한 거부와 재처리]({{< relref "lab-03-retry.md#result" >}})에서 그다음 단계를 볼 수 있습니다.

## 근거 자료

아래는 설치 버전과 같은 리비전의 Floci 공식 문서입니다. 이 클러스터에서 나온 출력은 [설치 절차서]({{< relref "install.md" >}})에서 확인할 수 있습니다.

[^1]: [Floci 2.6.0 · index](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/index.md)
[^2]: [Floci 2.6.0 · s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md)
[^3]: [Floci 2.6.0 · kubernetes](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/getting-started/kubernetes.md)
[^4]: [Floci 2.6.0 · iam](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/iam.md)
[^5]: [Floci 2.6.0 · cloudformation](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cloudformation.md)
[^6]: [Floci 2.6.0 · ce](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ce.md)
[^7]: [Floci 2.6.0 · bedrock-runtime](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/bedrock-runtime.md)
[^8]: [Floci 2.6.0 · athena](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/athena.md)
[^9]: [Floci 2.6.0 · cloudwatch](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cloudwatch.md)
[^10]: [Floci 2.6.0 · sqs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md)
[^11]: [Floci 2.6.0 · dynamodb](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md)
[^12]: [Floci 2.6.0 · api-gateway](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/api-gateway.md)
[^13]: [Floci 2.6.0 · rds](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/rds.md)
[^14]: [Floci 2.6.0 · SNS](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sns.md)
[^15]: [Floci 2.6.0 · EventBridge](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/eventbridge.md)
[^16]: [Floci 2.6.0 · Parameter Store](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ssm.md)
[^17]: [Floci 2.6.0 · EC2](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ec2.md)
