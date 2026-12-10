---
title: "실습 10 · 버킷 소유자와 모의 비용을 따로 확인하기"
linkTitle: "실습 10 · 버킷 소유자와 모의 비용을 따로 확인하기"
description: S3 태그에서 소유자를 확인하고 Cost Explorer에서 S3 서비스의 모의 비용과 단위를 읽습니다.
weight: 10
url: /lab-10-tags-cost.html
---

S3 태그에서 소유자를 확인하고 Cost Explorer에서 S3 서비스의 모의 비용과 단위를 읽습니다.

## 무엇을 비교하나? {#flow}

1. 전용 버킷에 `Owner=photo-lab`을 붙이고 합성 파일을 하나 올립니다. 태그 API로 다시 읽어 이름과 값을 대조합니다.
2. 현재 UTC 날짜부터 하루를 조회 구간으로 잡고 `SERVICE` 기준으로 묶습니다. 응답에서 S3 행의 서비스 이름·금액·통화를 확인합니다.
3. 파일과 버킷은 삭제하고 같은 버킷을 조회할 수 없는지 확인합니다.

## 직접 따라 하기 {#run}

터미널 A에서 [기존 Floci 연결 방법]({{< relref "install.md#connect" >}})대로 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 스크립트는 `127.0.0.1:4566`의 Floci 2.6.0인지 확인한 뒤 실행하며 실제 AWS 키는 필요 없습니다. [공통 연결 파일](labs/series/floci_lab.py)과 [이번 실습 코드](labs/series/10-tags-cost.py)를 같은 폴더에 각각 `floci_lab.py`와 `10-tags-cost.py`로 저장합니다. Python 3의 가상환경에서 다음과 같이 실행하세요. 격리 환경이라면 SDK를 먼저 준비합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 10-tags-cost.py
```

## 실습에 사용한 스크립트 {#scripts}

첫 번째 파일은 직접 실행하는 코드이고, `floci_lab.py`는 옆에 두고 불러오는 공통 파일입니다. 파일명을 펼치면 전체 코드를 볼 수 있습니다.

{{< lab-script "series/10-tags-cost.py" "이번 실습의 실행·검증 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 연결과 호출 시각 기록에 쓰는 공통 코드" >}}

## 실제 호출과 결과 {#result}

다음은 같은 실행에서 기록한 한국 시각(KST), SDK 메서드·인자, 확인한 값입니다. 매번 새 실습 이름을 쓰므로 그대로 입력할 필요는 없습니다. [전체 실행 기록](labs/series/10-tags-cost.txt)

```text
[2026-12-11 05:27:50 KST] GET /_floci/health
Floci 2.6.0 UP; lab = photo-142d8b449bc3
[2026-12-11 05:27:50 KST] create_bucket {"Bucket": "photo-142d8b449bc3"}
[2026-12-11 05:27:50 KST] put_bucket_tagging {"Bucket": "photo-142d8b449bc3", "Tagging": {"TagSet": [{"Key": "Owner", "Value": "photo-lab"}]}}
[2026-12-11 05:27:50 KST] get_bucket_tagging {"Bucket": "photo-142d8b449bc3"}
tags: [{'Key': 'Owner', 'Value': 'photo-lab'}]
[2026-12-11 05:27:50 KST] put_object photo-142d8b449bc3 photos/sample.bin bytes= 1048576
[2026-12-11 05:27:50 KST] get_cost_and_usage {"TimePeriod": {"Start": "2026-12-10", "End": "2026-12-11"}, "Granularity": "DAILY", "Metrics": ["UnblendedCost"], "GroupBy": [{"Type": "DIMENSION", "Key": "SERVICE"}]}
synthetic SERVICE: AmazonS3 0.0000007487 USD
PASS: Owner tag round trip; S3 service cost has amount and USD unit
[2026-12-11 05:27:50 KST] delete_object {"Bucket": "photo-142d8b449bc3", "Key": "photos/sample.bin"}
[2026-12-11 05:27:50 KST] delete_bucket {"Bucket": "photo-142d8b449bc3"}
[2026-12-11 05:27:50 KST] head_bucket {"Bucket": "photo-142d8b449bc3"}
observed: 404
CLEAN: sample object and bucket removed
```

## 정리와 해석 {#cleanup}

소유자 태그는 버킷의 속성이고 서비스별 금액은 조회 구간 전체의 모의 집계입니다. 이 금액을 태그 소유자의 청구액이나 실제 AWS 예상 요금으로 사용하면 안 됩니다. `PASS`는 위 비교를 통과한 시점, `CLEAN`은 정리 확인 또는 읽기 전용 실습 종료 시점입니다.

Floci 2.6.0 구현 문서: [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md) · [ce](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/ce.md)
