---
title: Floci로 어디까지 AWS를 실습할 수 있을까?
linkTitle: AWS 실습 범위
description: 연결부터 비용까지 여덟 가지 학습 목표를 나누고, 현재 구성에서 확인한 일과 다음에 검증할 일을 구별합니다.
weight: 4
---

**지금 시작하기 좋은 실습은 ‘S3에 사진 한 장을 올리면 SQS에 그 사진의 이름이 도착하는가?’입니다.** 파일을 올리고 다시 읽는 일, 큐 목록을 조회하는 일은 이미 확인했습니다. 두 서비스를 잇는 알림 전달은 아직 확인하지 않았습니다. Lambda나 실제 AWS 계정 없이도 이 차이를 배울 수 있습니다.[^2][^10]

기준은 `aws-lab`에 설치한 **Floci 2.6.0**입니다. [설치 기록]({{< relref "install.md#connect" >}})에는 한국 시각과 실제 출력이 있고, 이 문서에는 **실습 계획과 통과 기준**이 있습니다. 여기서 새 실습을 실행한 것은 아닙니다.

## 이 표를 읽는 두 가지 기준

1. **어떤 일을 배우는가?** AWS 상품이 아니라 **확인하려는 동작 하나**를 분류합니다. 앱의 요청을 처리하는 일은 *연결·실행·데이터·조정*, 그 앱을 운영하는 일은 *구성·변경, 신원·권한, 관측·복구, 비용·거버넌스*로 나눕니다. 같은 S3라도 파일을 읽으면 ‘데이터’, 읽기 권한을 거부하면 ‘신원·권한’입니다. 복합 실습은 이 단위로 쪼갭니다.
2. **이 환경에서 어디까지 판단할 수 있는가?** 아래 네 표시는 서비스 전체가 아니라 **각 행에 적힌 동작**에 붙습니다. 모든 AWS 상품을 나열한 목록은 아닙니다. 다른 서비스를 검토할 때도 [2.6.0 공식 API 목록](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/index.md)에서 해당 호출을 먼저 찾습니다. 목록에 있다는 이유만으로 실행 성공을 가정하지 않습니다.[^1]

| 표시 | 판단 기준 |
|---|---|
| **확인됨** | 이 설치에서 실행한 명령과 결과가 남아 있습니다. |
| **실습 후보** | 해당 버전 문서가 지원하며 현재 설정에서 시도할 수 있지만, 이 설치에서 성공을 확인하지 않았습니다. |
| **조건부** | 지금 설정만으로는 목표를 확인할 수 없습니다. 필요한 권한·실행기·엔진을 따로 준비해야 합니다. |
| **범위 밖** | 실제 AWS의 청구·성능·장애 보장처럼 에뮬레이터 결과로 판단할 수 없는 목표입니다. |

## 앱이 요청을 처리하는 일

| 역할과 질문 | 해 볼 실습 · 현재 상태 | 무엇을 보면 성공인가? |
|---|---|---|
| **연결** · 요청이 어디에 닿았나? | **확인됨:** 로컬 포트 포워딩으로 Floci 접속. **실습 후보:** API Gateway에서 백엔드 없이 고정 응답을 주는 `MOCK` 경로 만들기.[^12] | 전자는 상태 응답 `UP 2.6.0`을 확인했습니다. 후자는 설정 조회가 아니라 배포한 경로를 직접 호출해 지정한 상태 코드를 받아야 합니다. |
| **실행** · 누가 입력을 결과로 바꾸나? | **조건부:** Lambda에서 원본 사진으로 썸네일 생성. 현재는 함수 Pod를 만들 권한도 Docker 데몬도 없습니다.[^3] | 함수 등록이나 `Invoke`의 HTTP 성공만으로는 부족합니다. 다른 키로 저장된 결과물을 내려받아 이미지 크기가 실제로 줄었는지 봅니다. |
| **데이터** · 무엇을 저장하고 다시 읽나? | **확인됨:** S3 객체 쓰기·읽기·삭제. **실습 후보:** DynamoDB에 사진 ID와 처리 상태를 저장하고 갱신하기.[^11] | S3는 12바이트 파일의 원본과 내려받은 사본이 일치했습니다. DynamoDB는 같은 키를 다시 읽었을 때 변경한 상태가 나와야 합니다. |
| **조정** · 어떤 일이 다음 일을 깨우나? | **확인됨:** SQS 큐 목록 조회만. **실습 후보:** S3 객체 생성 → SQS 알림. 이후 SNS 토픽으로 한 메시지를 두 큐에 나눠 보내는 실습으로 확장할 수 있습니다.[^1][^2][^10] | S3 알림에서 방금 올린 파일의 버킷과 키를 찾습니다. SNS 실습이라면 **두 큐 각각**에서 같은 실습 식별자를 찾아야 합니다. |

## 그 앱을 운영하는 일

| 역할과 질문 | 해 볼 실습 · 현재 상태 | 무엇을 보면 성공인가? |
|---|---|---|
| **구성·변경** · 같은 구성을 다시 만들 수 있나? | **실습 후보:** CloudFormation 템플릿으로 SQS 큐 하나를 만들고 스택과 함께 삭제하기.[^5] | `CREATE_COMPLETE`만 보지 않습니다. SQS에서 해당 큐를 조회하고, 스택 삭제 뒤에는 같은 큐가 없어야 합니다. 지원하지 않는 자원도 가짜 ID를 받고 스택이 성공할 수 있습니다.[^5] |
| **신원·권한** · 같은 요청도 호출자에 따라 거부되나? | **조건부:** 같은 S3 객체를 두 신원으로 읽어 허용과 거부 비교. IAM 정책 집행은 기본 꺼짐이고 [설치 설정](install/values.yaml)에서도 켜지 않았습니다.[^4] | 정책을 저장한 것만으로는 부족합니다. 집행을 켠 별도 실습 구성에서 같은 객체를 읽었을 때 한쪽은 본문을, 다른 쪽은 `AccessDenied`를 받아야 합니다. |
| **관측·복구** · 어디서 멈췄고 되살릴 수 있나? | **실습 후보:** CloudWatch Logs에서 요청 ID로 실패 로그 찾기. SQS에서는 반복 처리에 실패한 메시지를 별도 큐(DLQ)로 보내고 다시 처리하기.[^9][^10] | 로그를 직접 기록한 뒤 같은 ID로 검색합니다. 복구 실습은 같은 ID의 메시지가 실패 큐에 들어갔다가 원래 큐에서 다시 처리돼야 끝납니다. |
| **비용·거버넌스** · 누구의 자원이고 무엇을 비용으로 보나? | **실습 후보:** 실습 버킷에 소유자 태그를 붙여 다시 조회하고, Cost Explorer에서 서비스별 모의 비용 읽기. **범위 밖:** 그 숫자로 실제 AWS 청구액 예측하기.[^2][^6] | 태그에는 지정한 소유자가 나와야 합니다. 비용 응답은 Floci의 자원 상태와 내장 가격표로 만든 값임을 구별해 읽습니다.[^6] |

## 이름은 같아도 검증 대상이 다른 경우

| 분야 | 이 환경에서 배울 수 있는 것 | 여기서 입증할 수 없는 것 |
|---|---|---|
| **컴퓨팅·DB** | EC2·RDS의 문서화된 관리 API로 자원 목록이나 설정을 다루는 것과, 그 자원 안에서 프로그램을 실행하는 일의 차이.[^1][^3] | EC2의 게스트 실행, RDS에 접속해 `SELECT`를 수행하는 실습은 **조건부**입니다. 현재 설치에는 해당 컨테이너를 실행할 Docker 데몬이 없습니다. DB 상태 조회가 SQL 성공을 뜻하지 않습니다.[^3][^13] |
| **분석·AI** | Bedrock Runtime의 기본 고정 응답으로 SDK가 응답 형식을 처리하는지 확인하는 것은 **실습 후보**입니다.[^7] | 주어진 데이터로 Athena SQL 결과를 얻는 것은 DuckDB 보조 컨테이너가 필요한 **조건부** 실습입니다. Bedrock의 고정 응답으로 실제 모델의 답변 품질을 평가하는 것은 **범위 밖**입니다.[^7][^8] |
| **운영 환경의 보장** | 로컬 실패를 만들어 재시도와 복구 절차를 확인할 수 있습니다. | 실제 가용 영역 장애 때의 복구 시간, 리전 간 지연, 서비스 한도에서의 처리량, 실제 청구 금액은 **범위 밖**입니다. |

현재는 `ClusterIP`와 로컬 포트 포워딩을 사용하고 일반 Pod 트래픽은 [기본 차단](install/isolation.yaml)합니다. 영구 볼륨이 없어 Pod 교체 뒤 데이터 보존도 전제하지 않습니다. Lambda를 다음에 다루려면 함수 Pod 실행 권한뿐 아니라 Floci와 함수 간 통신도 별도로 허용해야 합니다. 이 문서를 위해 권한이나 네트워크 정책을 바꾸지는 않았습니다.[^3]

## 첫 실습을 어디서 끝낼까? {#first-lab}

먼저 같은 실습 리전의 빈 버킷과 표준 큐를 만들고, 버킷에서 그 큐로 `s3:ObjectCreated:Put` 알림을 보내도록 설정합니다. **알림 설정을 마친 뒤** 파일을 올려야 이번 업로드를 관찰할 수 있습니다.[^2]

1. **데이터:** 고유한 키로 사진 한 장을 S3에 올리고, 내려받은 파일이 원본과 같은지 확인합니다.
2. **조정:** 같은 실습의 큐에서 `Records` 안에 **객체 생성 이벤트·버킷 이름·객체 키**가 모두 일치하는 메시지를 찾습니다. 알림 설정 직후 오는 `s3:TestEvent`에는 `Records`가 없습니다. 그 메시지만 받았다면 아직 통과가 아닙니다.[^2]
3. **정리:** 받은 메시지를 처리한 뒤 이번에 만든 객체·버킷·큐만 지웁니다. 실행 직전 시각(KST), 실제 명령, 출력은 [구축 기록]({{< relref "build-log.md" >}})에 남깁니다. 이 세 단계에 Lambda나 IAM 정책 변경은 필요하지 않습니다.

이렇게 하면 **S3 → SQS** 하나만으로 데이터 저장과 서비스 간 전달을 따로 입증할 수 있습니다. 썸네일 생성과 권한 거부·재처리는 그 뒤의 별도 실습입니다.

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
