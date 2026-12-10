---
title: "실습 15 · 접수한 사진 로그가 S3에도 도착했을까?"
description: "Data Firehose에 사진 처리 로그 세 줄을 한꺼번에 보냅니다. 접수 응답과 S3에 실제 저장된 GZIP 파일을 따로 확인합니다."
weight: 15
url: /lab-15-firehose-archive.html
---

Data Firehose에 사진 처리 로그 세 줄을 한꺼번에 보냅니다. 접수 응답과 S3에 실제 저장된 GZIP 파일을 따로 확인합니다.

## 어떤 API를 왜 연결할까? {#flow}

사진 한 장을 업로드하고 검수한 뒤 게시했습니다. 과정마다 작은 파일을 하나씩 만드는 대신, 앱은 각 단계를 한 줄짜리 JSON으로 보냅니다. 여러 줄을 모아 보관하는 일은 Firehose에 맡깁니다.

| 경계 | API와 확인 방법 | 이 값만으로 알 수 없는 것 |
|---|---|---|
| 앱 → Firehose | `PutRecordBatch`: `FailedPutCount`와 개별 `RecordId` 확인 | S3에 파일이 이미 있는지 |
| Firehose → S3 | GZIP, `audit/` 접두사, 버퍼 시간 5초·크기 1 MiB로 설정. `ListObjectsV2`로 도착 확인 | 파일 안에 세 줄이 모두 있는지 |
| S3 → 독자 | `GetObject` 후 압축을 풀어 업로드·검수·게시 순서와 원문 바이트 대조 | 다른 배치도 같은 수의 파일로 나뉠지 |

한 레코드가 끝나는 위치는 생산자가 넣은 줄바꿈(`\n`)으로 표시합니다. [실습 8](lab-08-settings-logs.html#result)이 요청 하나의 로그를 **찾는** 예라면, 이번에는 로그 묶음을 파일로 **보관하는** 예입니다.

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/15-firehose-archive.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 15-firehose-archive.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/15-firehose-archive.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/15-firehose-archive.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 05:56:56 KST] GET /_floci/health
[2026-12-11 05:56:56 KST] put_record_batch {"DeliveryStreamName": "photo-9f48529f47b6", "Records": [{"Data": "b'{\"photoId\": \"photo-9f48529f47b6\", \"step\": \"uploaded\"}\\n'"}, {"Data": "b'{\"photoId\": \"photo-9f48529f47b6\", \"step\": \"reviewed\"}\\n'"}, {"Data": "b'{\"photoId\": \"photo-9f48529f47b6\", \"step\": \"published\"}\\n'"}]}
RESULT: accepted=3; FailedPutCount=0
RESULT: objects at first check after acceptance = 0
[2026-12-11 05:57:02 KST] get_object {"Bucket": "photo-9f48529f47b6", "Key": "audit/2026/12/10/20/photo-9f48529f47b6-1-2026-12-10-20-55-01-db7a63c0-97e0-4243-afb2-a1f5b8e3d510.gz"}
RESULT: gzip objects=1; decoded rows=3; steps=uploaded,reviewed,published
PASS: downloaded archive matches all three original JSON lines byte for byte
observed: ResourceNotFoundException
observed: 404
observed: NoSuchEntity
CLEAN: delivery stream, archive bucket and role absent
```

## 결과 읽기와 정리 {#cleanup}

접수 직후 첫 S3 목록은 비어 있었습니다. 스크립트가 잠시 기다려 다시 조회하자 압축 객체 하나가 보였고, 풀어 보니 보낸 세 줄과 바이트까지 같았습니다. S3에 쓰는 코드는 생산자 스크립트에 없습니다. 실습 후 전송 스트림을 삭제하고, 전용 버킷 안의 객체·버킷·역할을 정리했습니다. **5초는 버퍼 설정이지 전달 시간 보장이 아닙니다.** 실제 AWS의 권한 정책 적합성, 대량 전송 성능이나 재시도 시 중복은 시험하지 않았습니다.

**이해 확인:** `PutRecordBatch`의 HTTP 응답이 성공인데도 일부 로그를 다시 보내야 할 수 있을까요? 배치 응답에서는 개별 실패가 있을 수 있으므로 `FailedPutCount`와 각 레코드 결과를 봐야 합니다.

Floci 2.6.0 구현 문서: [Data Firehose](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/firehose.md) · [S3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md)
