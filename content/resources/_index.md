---
title: 리소스·API 가이드
linkTitle: 리소스·API 가이드
description: 파일 한 장을 저장하는 S3부터 비용을 읽는 Cost Explorer까지, 148개 서비스·API의 쓰임새와 첫 호출을 찾아보세요.
weight: 7
url: /resources/
---

**처음이라면 사진 한 장을 따라가 보세요.** [S3](s3.html)에 사진을 저장하면 [SQS](sqs.html)는 파일 대신 버킷과 키가 적힌 알림을 받습니다. 작업자는 그 키로 원본을 읽습니다. [실습 1: 실제 알림과 업로드한 키 대조하기]({{< relref "lab-01-s3-sqs.md#event" >}})에서 두 값을 나란히 볼 수 있습니다.

148개는 [Floci 공식 지원표](https://github.com/floci-io/floci/blob/76d1ac13ecde20780012ba9fab11a8e1c23109d0/docs/services/index.md#service-matrix)의 서비스·API 행 수입니다. 하나의 서비스라도 설정을 관리하는 API와 데이터를 읽고 쓰는 API가 별도 행이면 나누어 설명합니다. [이 사이트의 설치 버전(2.6.0) 목록]({{< relref "/aws-service-catalog.md#count" >}})은 146개입니다. 이후 추가된 [Kinesis Video Streams](kinesis-video-streams.html)와 [CloudWatch Observability Admin](cloudwatch-observability-admin.html)은 설치 버전의 실행 결과가 아닌 문서 기준으로 소개합니다.
