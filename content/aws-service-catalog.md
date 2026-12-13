---
title: Floci에서 실습할 AWS 서비스·API 146개 전체 목록
linkTitle: 2.6.0 지원 목록
description: Floci 2.6.0의 공식 목록을 여덟 가지 역할로 나눴습니다. 서비스 이름으로 대표 호출과 실습 대상을 찾을 수 있습니다.
weight: 5
---

사진을 **저장**하려면 [데이터](#data)에서 S3를, 업로드 소식을 **전달**하려면 [조정](#coordinate)에서 SQS를, 그 소식에 따라 함수를 **실행**하려면 [실행](#run)에서 Lambda를 찾으세요. 서비스 이름을 누르면 이 환경에 설치한 버전의 Floci 문서로 이동합니다.

**구성과 사용법이 필요할 때:** [리소스·API 가이드 148개]({{< relref "resources/_index.md" >}})에서 서비스별 예와 연계 방법을 볼 수 있습니다. 아래 표는 설치 버전 기준으로 유지합니다.

## 무엇을 하나로 세었나? {#count}

[Floci 2.6.0 공식 지원표(Service Matrix)](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/index.md#service-matrix)의 **한 행을 한 항목**으로 셌습니다. 그래서 DynamoDB와 DynamoDB Streams는 두 항목이고, API Gateway v1과 v2도 따로 나옵니다. **146은 독립된 AWS 제품 수나 이 클러스터에서 성공한 실습 수가 아닙니다.** 표의 ‘원본 번호’는 공식 표의 행 순서입니다.

[설치 점검]({{< relref "install.md#connect" >}})에서는 S3 파일 쓰기·읽기·삭제와 SQS 큐 목록 조회를 확인했습니다. [첫 실습]({{< relref "lab-01-s3-sqs.md#event" >}})에서는 S3 객체 생성 알림을 SQS에서 받아 버킷과 키를 대조했습니다. 별도 VM에서 확인한 Lambda·IAM·SQS 동작은 해당 행에 따로 표시했습니다. 그 밖에 ‘이 설치에서 확인됨’ 표시가 없는 행은 해당 버전의 문서를 보고 고른 **실습 후보**입니다. API 응답이 나온다고 실제 서버가 기동하거나 모델이 추론하거나 AWS에 요금이 청구된 것은 아닙니다. 처음이라면 [대표 서비스 13개와 구성 조건]({{< relref "aws-lab-scope.md#service-catalog" >}})부터 보세요.

## 분류 기준과 항목 수 {#groups}

**분류 질문은 ‘이 항목의 대표 실습이 맡는 일은 무엇인가?’입니다.** 앱이 요청을 처리할 때 하는 네 가지 일과, 그 앱을 운영할 때 하는 네 가지 일로 나눴습니다. 여러 역할이 있는 제품도 아래에 고른 *대상과 동작*을 기준으로 한 곳에만 넣습니다. 조회(`Get…`)라는 동사가 같아도 읽은 것이 로그면 **관측·복구**, 사용 권한이면 **신원·권한**, 업무 데이터면 **데이터**입니다.

예를 들어 DynamoDB는 항목의 값을 저장하므로 **데이터**, DynamoDB Streams는 값이 바뀐 사실을 소비자에게 전달하므로 **조정**입니다. CloudFormation은 자원을 만들고 바꾸는 도구라 **구성·변경**, CloudTrail은 누가 무엇을 바꿨는지 기록하는 도구라 **관측·복구**입니다. 이 분류는 AWS의 상품 분류가 아니라 실습을 찾기 위한 색인입니다.

| 누구의 일 | 분류 바로가기 | 구분 기준 | 항목 수 |
|---|---|---|---:|
| 앱 | [연결](#connect) | 요청이 도달할 주소·경로·접속점을 정한다. | 13 |
| 앱 | [실행](#run) | 함수·인스턴스·작업·모델에 계산을 맡기거나 그 실행 환경을 다룬다. | 25 |
| 앱 | [데이터](#data) | 업무 데이터를 보관·이동하거나 질의해서 값을 얻는다. | 25 |
| 앱 | [조정](#coordinate) | 이벤트나 메시지로 다음 작업·수신자·실행 시점을 정한다. | 17 |
| 운영 | [구성·변경](#configure) | 설정값·배포물·배포 절차를 만들거나 바꾼다. | 12 |
| 운영 | [신원·권한](#protect) | 접근 주체·허용 범위·보호 수단을 다루거나 보안 위협을 점검한다. | 26 |
| 운영 | [관측·복구](#observe) | 운영 증거를 남기고 상태를 살피거나 장애·복구에 대비한다. | 11 |
| 운영 | [비용·거버넌스](#govern) | 계정·조직 전체의 자원 목록, 운영 기준, 비용을 관리한다. | 17 |
| | **합계** | **중복 없이 원본 전체** | **146** |

## 연결 · 13개 {#connect}

| 원본 번호 | 서비스·API (Floci 문서) | 대표 호출 | 실습에서 볼 것 |
|---:|---|---|---|
| 053 | [Amazon Connect](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/connect.md) | `DescribeInstance` | 고객 문의를 받는 연락 센터 인스턴스 정보 조회 |
| 012 | [API Gateway v1](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/api-gateway.md) | `GetRestApis` | 요청을 받을 REST API 목록 조회 |
| 013 | [API Gateway v2](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/api-gateway.md?plain=1#L892) | `GetRoutes` | HTTP API에서 메서드와 경로별 라우트 확인 |
| 094 | [AppSync](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/appsync.md) | `GetGraphqlApi` | 클라이언트가 호출할 GraphQL API 주소 확인 |
| 130 | [Cloud Map](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cloudmap.md) | `GetService` | 서비스 검색에 등록한 이름과 네임스페이스 확인 |
| 124 | [CloudFront](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cloudfront.md) | `GetDistributionConfig` | 콘텐츠 배포의 원본과 캐시 경로 설정 조회 |
| 082 | [EC2 Instance Connect](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ec2-instance-connect.md) | `SendSSHPublicKey` | 실습 인스턴스에 임시 SSH 공개 키 전달. 실제 접속에는 게스트 필요 |
| 101 | [ELB Classic (v1)](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/elb-classic.md) | `DescribeInstanceHealth` | 클래식 로드 밸런서가 반환하는 인스턴스 상태 확인 |
| 100 | [ELB v2](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/elb.md) | `DescribeLoadBalancers` | v2 로드 밸런서의 유형과 주소 확인 |
| 020 | [Global Accelerator](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/globalaccelerator.md) | `DescribeAccelerator` | 트래픽 진입점인 가속기의 설정 조회 |
| 145 | [IoT Core](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/iot.md) | `CreateThing` | 연결할 테스트 기기의 이름과 속성을 레지스트리에 등록 |
| 127 | [Route 53 Resolver](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/route53resolver.md) | `GetResolverEndpoint` | DNS 질의를 전달할 리졸버 엔드포인트 확인 |
| 126 | [Route53](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/route53.md) | `GetHostedZone` | DNS 레코드를 담는 호스팅 영역 확인 |

[분류표로 돌아가기](#groups)

## 실행 · 25개 {#run}

| 원본 번호 | 서비스·API (Floci 문서) | 대표 호출 | 실습에서 볼 것 |
|---:|---|---|---|
| 095 | [Amazon Bedrock](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/bedrock.md) | `ListFoundationModels` | 호출 대상으로 표시되는 기반 모델 목록 확인 |
| 128 | [Amazon SageMaker](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sagemaker.md) | `DescribeModel` | 배포할 모델의 컨테이너·모델 설정 확인 |
| 104 | [Application Auto Scaling](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/applicationautoscaling.md) | `DescribeScalableTargets` | 앱에서 자동으로 늘리거나 줄일 용량 항목 확인 |
| 103 | [Auto Scaling](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/autoscaling.md) | `DescribeAutoScalingGroups` | 인스턴스 그룹의 최소·최대·희망 용량 비교 |
| 107 | [AWS Batch](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/batch.md) | `DescribeJobQueues` | 배치 작업이 실행을 기다릴 작업 큐 확인 |
| 098 | [Bedrock AgentCore](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/bedrock-agentcore.md?plain=1#L145) | `InvokeAgentRuntime` | 호출이 돌려주는 고정 응답 확인. 에이전트는 실행되지 않음 |
| 097 | [Bedrock AgentCore Control](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/bedrock-agentcore.md) | `GetAgentRuntime` | 등록한 에이전트 실행 환경의 설정 조회 |
| 096 | [Bedrock Runtime](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/bedrock-runtime.md) | `Converse` | 기본 모드의 고정 응답 형식 확인. 실제 모델 추론은 아님 |
| 134 | [Comprehend](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/comprehend.md) | `DetectSentiment` | 감정 분석 응답의 필드 확인. 기본값은 고정 응답 |
| 081 | [EC2](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ec2.md) | `DescribeInstances` | 인스턴스 목록과 상태 확인. 게스트 프로그램 실행은 별도 조건 |
| 079 | [ECS](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ecs.md) | `DescribeTaskDefinition` | 컨테이너 작업의 이미지·실행 설정 읽기 |
| 099 | [EKS](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/eks.md) | `DescribeCluster` | Kubernetes 클러스터 설정 조회. Pod 구동 증거와 구별 |
| 075 | [EMR](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/emr.md) | `DescribeStep` | EMR 클러스터에 제출한 처리 단계의 상태 확인 |
| 076 | [EMR on EKS](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/emr-containers.md) | `DescribeVirtualCluster` | 데이터 처리 작업이 올라갈 가상 클러스터 조회 |
| 077 | [EMR Serverless](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/emr-serverless.md) | `GetJobRun` | 서버리스 작업의 상태 조회. 기본 모드의 성공은 Spark 실행 증거가 아님 |
| 009 | [Lambda](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/lambda.md) | `GetFunctionConfiguration` | 함수 설정 조회. 별도 VM의 `Invoke`·PNG 생성은 [실습 2 · 썸네일 생성]({{< relref "lab-02-thumbnail.md#result" >}})에서 확인 |
| 010 | [Lambda MicroVMs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/lambda-microvms.md) | `ListMicrovmImages` | MicroVM에 쓸 이미지 목록 조회 |
| 011 | [Lambda Web Functions](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/lambda-web-functions.md) | `ListWebFunctionRevisions` | 웹 함수에 등록된 코드 리비전 비교 |
| 083 | [Lightsail](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/lightsail.md) | `create-instances` | 경량 인스턴스 생성 요청 살펴보기. 일부 자원은 미구현 오류를 반환 |
| 024 | [Managed Service for Apache Flink](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/kinesisanalytics.md) | `DescribeApplication` | 스트림을 처리할 Flink 애플리케이션의 설정·상태 조회 |
| 135 | [Rekognition](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/rekognition.md) | `DetectLabels` | 이미지 라벨 응답의 구조 확인. 기본값은 모의 라벨 |
| 129 | [SageMaker Runtime](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sagemaker.md?plain=1#L91) | `POST /endpoints/{EndpointName}/invocations` | 호스팅 엔드포인트 호출. 실제 추론에는 모델 컨테이너 필요 |
| 133 | [Textract](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/textract.md) | `DetectDocumentText` | 고정 응답에서 문서 글자 블록 읽기. 실제 OCR은 아님 |
| 137 | [Transcribe](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/transcribe.md) | `GetTranscriptionJob` | 음성 변환 작업의 상태 확인. 실제 전사는 하지 않음 |
| 136 | [Translate](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/translate.md) | `TranslateText` | 번역 응답의 필드 확인. 기본 설정은 입력 문장을 그대로 반환 |

[분류표로 돌아가기](#groups)

## 데이터 · 25개 {#data}

| 원본 번호 | 서비스·API (Floci 문서) | 대표 호출 | 실습에서 볼 것 |
|---:|---|---|---|
| 065 | [Athena](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/athena.md) | `GetNamedQuery` | 이름을 붙여 저장한 SQL 질의문 읽기 |
| 058 | [Aurora DSQL](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dsql.md) | `GetCluster` | 분산 SQL 클러스터 정보 조회. SQL 접속에는 백엔드 필요 |
| 125 | [CloudFront KeyValueStore](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cloudfront.md?plain=1#L569) | `GetKey` | 엣지 키-값 저장소에서 키로 값 읽기 |
| 144 | [DataSync](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/datasync.md) | `DescribeTask` | 파일 복사 작업의 원본·대상 위치 확인 |
| 070 | [DMS](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dms.md) | `DescribeEndpoints` | 데이터 이전에 쓸 원본·대상 엔드포인트 확인 |
| 069 | [DocumentDB](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/docdb.md) | `DescribeDBClusters` | 문서 데이터베이스 클러스터 설정 확인 |
| 007 | [DynamoDB](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md) | `PutItem` · `GetItem` | 사진 ID로 처리 상태를 저장하고 다시 읽기 |
| 080 | [EFS](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/efs.md) | `DescribeFileSystems` | 공유 파일시스템의 ID와 상태 조회 |
| 056 | [ElastiCache](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/elasticache.md) | `DescribeReplicationGroups` | 캐시 복제 그룹 구성 조회 |
| 066 | [Glue](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/glue.md) | `GetTable` | 데이터 카탈로그에서 테이블의 컬럼과 저장 위치 확인 |
| 146 | [IoT Data](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/iot.md?plain=1#L191) | `GetThingShadow` | 기기 섀도에 저장된 상태 문서 읽기 |
| 057 | [MemoryDB](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/memorydb.md) | `DescribeClusters` | 인메모리 데이터베이스 클러스터 조회 |
| 068 | [Neptune](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/neptune.md) | `DescribeDBClusters` | 그래프 데이터베이스 클러스터 정보 조회 |
| 091 | [OpenSearch](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/opensearch.md) | `DescribeDomain` | 검색 인덱스를 운영할 도메인의 설정 조회 |
| 071 | [QuickSight](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/quicksight.md) | `DescribeDashboard` | 분석 대시보드의 정의와 상태 조회 |
| 059 | [RDS](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/rds.md) | `DescribeDBInstances` | DB 인스턴스 상태 조회. 실제 SQL 접속에는 DB 엔진 필요 |
| 060 | [RDS Data API](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/rds-data.md) | `ExecuteStatement` | 실행 중인 호환 DB를 전제로 HTTP API에서 SQL 결과 확인 |
| 072 | [Redshift](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/redshift.md) | `DescribeClusters` | 데이터 웨어하우스 클러스터 정보 조회 |
| 073 | [Redshift Data API](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/redshift-data.md) | `DescribeStatement` | 요청 ID로 SQL 문의 처리 상태 확인 |
| 074 | [Redshift Serverless](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/redshift-serverless.md) | `GetWorkgroup` | 서버리스 데이터 웨어하우스 작업 그룹 조회 |
| 004 | [S3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md) | `PutObject` · `GetObject` | 파일을 올린 뒤 내려받아 원본과 비교. **이 설치에서 확인됨** |
| 006 | [S3 Tables](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3tables.md) | `GetTable` | 테이블 버킷 안의 테이블과 저장 위치 조회 |
| 005 | [S3 Vectors](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3vectors.md) | `QueryVectors` | 벡터 인덱스에서 입력 벡터와 가까운 항목 찾기 |
| 061 | [Timestream for InfluxDB](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/timestream-influxdb.md) | `GetDbInstance` | 시계열 데이터를 담을 InfluxDB 인스턴스 정보 조회 |
| 143 | [Transfer Family](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/transfer.md) | `DescribeServer` | 파일 전송 서버의 프로토콜과 상태 조회 |

[분류표로 돌아가기](#groups)

## 조정 · 17개 {#coordinate}

| 원본 번호 | 서비스·API (Floci 문서) | 대표 호출 | 실습에서 볼 것 |
|---:|---|---|---|
| 054 | [Amazon AppIntegrations](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/appintegrations.md) | `GetEventIntegration` | 외부 이벤트를 앱에 전달하는 통합 설정 확인 |
| 063 | [Amazon MQ](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/amazonmq.md) | `DescribeBroker` | 메시지를 전달할 브로커 구성 조회 |
| 078 | [Data Firehose](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/firehose.md) | `DescribeDeliveryStream` | 레코드를 묶어 전달할 스트림의 목적지 조회 |
| 008 | [DynamoDB Streams](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dynamodb.md?plain=1#L160) | `GetRecords` | 테이블 변경을 켠 뒤 스트림에서 변경 레코드 읽기 |
| 032 | [EventBridge](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/eventbridge.md) | `DescribeRule` | 어떤 이벤트를 전달할지 정하는 규칙 확인 |
| 035 | [EventBridge Pipes](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/pipes.md) | `DescribePipe` | 파이프의 이벤트 원본과 전달 대상 확인 |
| 034 | [EventBridge Scheduler](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/scheduler.md) | `GetSchedule` | 예약한 시각과 호출 대상 확인 |
| 033 | [EventBridge V2](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/eventbridgev2.md) | `DescribeSubscriber` | v2 이벤트 버스에 등록한 구독자의 필터 확인 |
| 023 | [Kinesis](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/kinesis.md) | `PutRecord` · `GetRecords` | 스트림에 보낸 이벤트를 소비자 쪽에서 읽기 |
| 062 | [MSK](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/msk.md) | `DescribeCluster` | Kafka 이벤트를 중계할 클러스터의 설정 조회 |
| 064 | [MWAA](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/mwaa.md) | `GetEnvironment` | Airflow 워크플로를 관리할 환경 설정 조회 |
| 089 | [SES](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ses.md) | `GetTemplate` | 메일 알림에 쓸 제목·본문 템플릿 확인 |
| 090 | [SES v2](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ses.md?plain=1#L318) | `GetEmailIdentity` | v2 메일 API에서 발신 주소나 도메인의 검증 상태 확인 |
| 003 | [SNS](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sns.md) | `ListSubscriptionsByTopic` | 토픽별 알림 구독자 목록 확인 |
| 002 | [SQS](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sqs.md) | `ListQueues` · `ReceiveMessage` | 표준 큐 목록 조회와 S3 업로드 알림 수신. **이 설치에서 확인됨**. 별도 VM의 실패 큐 이동·복귀는 [실습 3 · 권한 거부와 재처리]({{< relref "lab-03-retry.md#result" >}})에서 확인 |
| 028 | [Step Functions](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/step-functions.md) | `DescribeStateMachine` | 단계별 작업 순서를 정의한 상태 머신 조회 |
| 029 | [SWF](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/swf.md) | `DescribeWorkflowType` | 등록한 워크플로 유형과 버전 조회 |

[분류표로 돌아가기](#groups)

## 구성·변경 · 12개 {#configure}

| 원본 번호 | 서비스·API (Floci 문서) | 대표 호출 | 실습에서 볼 것 |
|---:|---|---|---|
| 092 | [AppConfig](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/appconfig.md) | `ListConfigurationProfiles` | 앱 환경에 배포할 설정 프로필 확인 |
| 093 | [AppConfigData](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/appconfig.md?plain=1#L90) | `GetLatestConfiguration` | 설정 세션에서 앱이 받아갈 최신 설정 읽기 |
| 031 | [Cloud Control API](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cloudcontrol.md) | `GetResource` | 자원 유형과 식별자로 선언한 속성 조회 |
| 030 | [CloudFormation](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cloudformation.md) | `DescribeStacks` | 템플릿으로 만든 스택 상태를 실제 생성 자원과 대조 |
| 123 | [CodeArtifact](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/codeartifact.md) | `ListRepositories` | 빌드에 필요한 패키지 저장소 목록 조회 |
| 106 | [CodeBuild](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/codebuild.md) | `BatchGetProjects` | 빌드 프로젝트의 소스·환경 설정 확인 |
| 108 | [CodeDeploy](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/codedeploy.md) | `GetApplication` | 코드 배포 대상 애플리케이션 설정 조회 |
| 122 | [CodeGuru Reviewer](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/codegurureviewer.md) | `DescribeRepositoryAssociation` | 코드 검토에 연결된 저장소 확인 |
| 109 | [CodePipeline](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/codepipeline.md) | `StartPipelineExecution` | 실습용 파이프라인을 시작하고 실행 ID로 진행 단계 찾기 |
| 085 | [ECR](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ecr.md) | `DescribeRepositories` | 배포용 컨테이너 이미지를 둘 저장소 확인 |
| 105 | [Elastic Beanstalk](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/elastic-beanstalk.md) | `DescribeApplicationVersions` | 환경에 배포할 애플리케이션 버전 목록 조회 |
| 001 | [SSM](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ssm.md) | `GetParameter` | 설정 이름으로 Parameter Store 값을 읽기 |

[분류표로 돌아가기](#groups)

## 신원·권한 · 26개 {#protect}

| 원본 번호 | 서비스·API (Floci 문서) | 대표 호출 | 실습에서 볼 것 |
|---:|---|---|---|
| 084 | [ACM](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/acm.md) | `DescribeCertificate` | 테스트 인증서의 도메인과 상태 조회 |
| 052 | [Amazon Detective](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/detective.md) | `ListGraphs` | 보안 조사용 행동 그래프 목록 조회 |
| 049 | [Amazon Inspector](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/inspector2.md) | `BatchGetAccountStatus` | 계정별 검사 활성 상태 확인. 실제 취약점 스캔은 아님 |
| 048 | [Amazon Macie](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/macie2.md) | `GetMacieSession` | 민감 데이터 탐지 서비스의 활성 상태 조회 |
| 050 | [Amazon Verified Permissions](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/verifiedpermissions.md) | `GetPolicyStore` | 인가 정책을 담는 저장소 조회 |
| 111 | [AWS Network Firewall](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/network-firewall.md) | `DescribeFirewallPolicy` | 네트워크 방화벽 정책에 연결된 규칙 그룹 확인 |
| 016 | [AWS Sign-In](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/iam.md?plain=1#L12) | `AuthorizeOAuth2Access` | 로컬 CLI 로그인에서 동의 후 인증 코드가 발급되는 흐름 살펴보기 |
| 110 | [AWS Signer](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/signer.md) | `GetSigningProfile` | 배포물 서명에 쓰는 프로필 확인 |
| 022 | [CloudHSM v2](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cloudhsmv2.md) | `DescribeClusters` | 하드웨어 보안 모듈 클러스터 정보 조회. 실제 보안 하드웨어 검증은 제외 |
| 018 | [Cognito](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cognito.md) | `ListUserPools` | 앱 사용자를 관리하는 사용자 풀 조회 |
| 019 | [Cognito Identity](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cognitoidentity.md) | `DescribeIdentityPool` | 앱 사용자의 AWS 자격 증명에 쓰이는 자격 증명 풀 설정 조회 |
| 041 | [GuardDuty](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/guardduty.md) | `ListDetectors` | 위협 탐지기 목록 조회. 실제 트래픽 분석과 구분 |
| 014 | [IAM](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/iam.md) | `ListRoles` | 역할 목록 조회는 후보. 별도 VM에서 함수 역할의 `s3:GetObject` 거부·복구 확인: [실습 3 · 권한 거부와 재처리]({{< relref "lab-03-retry.md#result" >}}) |
| 043 | [IAM Access Analyzer](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/access-analyzer.md) | `GetAnalyzer` | 권한 분석기 설정 조회 |
| 044 | [IAM Identity Center (SSO Admin)](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ssoadmin.md) | `DescribePermissionSet` | 계정에 할당할 권한 집합 조회 |
| 046 | [IAM Identity Center Access Portal](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ssoportal.md) | `ListAccountRoles` | 접근 포털에서 선택할 수 있는 계정 역할 조회 |
| 045 | [IAM Identity Center OIDC](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ssooidc.md) | `RegisterClient` | 로그인 토큰을 요청할 로컬 OIDC 클라이언트 등록 |
| 047 | [Identity Store](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/identitystore.md) | `DescribeGroup` | 디렉터리에 등록한 그룹 정보 조회 |
| 021 | [KMS](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/kms.md) | `DescribeKey` | 암호화 키의 용도와 상태 조회 |
| 067 | [Lake Formation](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/lakeformation.md) | `ListPermissions` | 데이터 레이크 자원에 부여한 권한 조회 |
| 025 | [Payment Cryptography](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/payment-cryptography.md) | `GetKey` | 결제 암호화용 테스트 키의 용도 조회 |
| 026 | [Payment Cryptography data plane](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/payment-cryptography-data.md) | `GenerateMac` · `VerifyMac` | 테스트 메시지의 인증 코드를 만든 뒤 검증 |
| 027 | [Secrets Manager](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/secrets-manager.md) | `GetSecretValue` | 가짜 비밀 값만 저장하고 이름으로 읽기 |
| 051 | [Security Hub](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/securityhub.md) | `DescribeHub` | 보안 결과를 모으는 허브 설정 확인 |
| 015 | [STS](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/sts.md) | `GetCallerIdentity` | 요청을 보낸 로컬 주체의 계정과 ARN 확인 |
| 102 | [WAF v2](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/wafv2.md) | `GetWebACL` | 웹 요청을 허용하거나 차단할 규칙 목록 읽기 |

[분류표로 돌아가기](#groups)

## 관측·복구 · 11개 {#observe}

| 원본 번호 | 서비스·API (Floci 문서) | 대표 호출 | 실습에서 볼 것 |
|---:|---|---|---|
| 055 | [Amazon Data Lifecycle Manager](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/dlm.md) | `GetLifecyclePolicy` | 스냅샷 보존·생성 정책 확인. 복구 성공과는 별개 |
| 120 | [AWS Backup](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/backup.md) | `ListBackupVaults` | 복구 지점을 담는 백업 보관소 목록 확인 |
| 131 | [AWS Config](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/config.md) | `DescribeConfigRuleEvaluationStatus` | 자원 구성 규칙의 평가 상태 조회 |
| 121 | [AWS FIS](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/fis.md) | `GetExperiment` | 장애 실험의 기록과 상태 조회. 실제 장애 유발과 구분 |
| 132 | [CloudTrail](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cloudtrail.md) | `DescribeTrails` | API 호출 이력을 남길 추적 설정 확인 |
| 037 | [CloudWatch Logs](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cloudwatch.md) | `GetLogEvents` | 로그 스트림에 남긴 메시지 읽기 |
| 038 | [CloudWatch Metrics](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cloudwatch.md?plain=1#L431) | `GetMetricStatistics` | 기록한 지표를 시간 구간별로 조회 |
| 036 | [CloudWatch OAM](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/oam.md) | `ListSinks` | 계정 간 관측 데이터 연결에 쓰는 수집 지점 조회 |
| 039 | [CloudWatch RUM](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/rum.md) | `GetAppMonitor` | 사용자 환경을 관측할 앱 모니터 설정 확인 |
| 119 | [Managed Prometheus (AMP)](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/managed-prometheus.md) | `DescribeWorkspace` | Prometheus 지표를 모을 작업 공간 확인 |
| 040 | [X-Ray](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/xray.md) | `GetTraceSummaries` | 시간 구간을 지정해 요청 추적 요약 조회 |

[분류표로 돌아가기](#groups)

## 비용·거버넌스 · 17개 {#govern}

| 원본 번호 | 서비스·API (Floci 문서) | 대표 호출 | 실습에서 볼 것 |
|---:|---|---|---|
| 042 | [AWS Account Management](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/account.md) | `GetAlternateContact` | 계정 용도별 대체 연락처를 테스트 값으로 확인 |
| 114 | [AWS Budgets](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/budgets.md) | `DescribeBudget` | 예산 한도와 기간 확인. 실제 청구 알림은 아님 |
| 117 | [AWS Marketplace](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/marketplace.md) | `DescribeChangeSet` | 마켓플레이스 상품 변경 요청의 상태 확인. 실제 거래는 아님 |
| 115 | [AWS RAM](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ram.md) | `GetResourceShares` | 계정 간 공유하도록 등록한 자원 묶음 조회 |
| 086 | [AWS Resource Groups](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/resource-groups.md) | `ListGroupResources` | 같은 기준으로 묶은 자원 목록 확인 |
| 112 | [AWS Service Catalog](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/service-catalog.md) | `ListPortfolios` | 조직이 배포를 허용한 제품 포트폴리오 확인 |
| 142 | [BCM Data Exports](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/bcm-data-exports.md) | `GetExport` | 비용 데이터 내보내기 설정 확인 |
| 141 | [BCM Pricing Calculator](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/bcm-pricing-calculator.md) | `GetWorkloadEstimate` | 샘플 워크로드의 예상 비용 조회. 청구서와 구분 |
| 116 | [Control Catalog](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/controlcatalog.md) | `ListControls` | 조직에서 적용할 통제 항목 목록 조회 |
| 118 | [Control Tower](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/controltower.md) | `GetLandingZone` | 여러 계정을 관리하는 랜딩 존의 설정 조회 |
| 140 | [Cost and Usage Reports](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/cur.md) | `DescribeReportDefinitions` | 비용·사용량 보고서의 대상과 주기 확인 |
| 139 | [Cost Explorer](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ce.md) | `GetCostAndUsage` | 기간별 비용 조회 응답 읽기. 실제 사용료가 아닌 모의 데이터 |
| 017 | [Organizations](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/organizations.md) | `ListRoots` | 조직 계층의 최상위 루트 확인 |
| 138 | [Pricing](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/pricing.md) | `GetProducts` | 제품 속성에 맞는 가격표 항목 찾기 |
| 088 | [Resource Explorer](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/resource-explorer.md) | `Search` | 색인에서 이름이나 유형으로 자원 찾기 |
| 087 | [Resource Groups Tagging API](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/resource-groups-tagging.md) | `GetResources` | 태그 조건으로 자원 목록 조회 |
| 113 | [Service Quotas](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/servicequotas.md) | `GetServiceQuota` | 서비스 자원 한도 조회. 실제 계정 한도와는 별개 |

[분류표로 돌아가기](#groups)
