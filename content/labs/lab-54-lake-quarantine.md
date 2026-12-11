---
title: "실습 54 · 데이터 품질: 잘못된 주문 한 줄 때문에 전부 버려야 할까?"
description: "주문 수량 2, -7, 3을 그대로 합산한 결과와 검증을 통과한 행만 합산한 결과를 비교합니다. 거절한 행은 원본 줄 번호와 사유를 붙여 별도로 보관합니다."
weight: 54
url: /lab-54-lake-quarantine.html
---

주문 수량 2, -7, 3을 그대로 합산한 결과와 검증을 통과한 행만 합산한 결과를 비교합니다. 거절한 행은 원본 줄 번호와 사유를 붙여 별도로 보관합니다.

## 설계 선택과 호출 흐름 {#flow}

**선택 기준:** 일부 누락을 허용하는 집계라면 정상 행부터 전달하고 오류 행은 조사할 수 있게 분리합니다. 모든 행이 맞아야 하는 일일 결산이라면 부분 집계를 확정하지 말고 배치 전체를 보류하는 편이 낫습니다.

1. 원본 JSONL을 S3의 `raw/`에 보관합니다. Python 작업자가 다시 내려받아 ‘수량은 양의 정수’라는 규칙을 적용합니다.
2. 정상 행은 `validated/`로, 거절 행은 `quarantine/`으로 씁니다. 거절 사유와 원본 키·줄 번호를 함께 남깁니다.
3. 세 객체를 다시 읽습니다. 원본 바이트가 그대로인지, 정상 두 행만 집계에 들어갔는지, 격리된 한 행이 실제 원본 두 번째 줄과 같은지 확인합니다.

**질문의 출처:** [r/dataengineering의 ‘파이프라인에서 유효하지 않은 데이터를 어떻게 처리하나?’](https://www.reddit.com/r/dataengineering/comments/kh3vid/what_do_you_do_to_invalid_data_in_your_pipeline/)는 공개 임베드로 질문 제목을 확인했습니다. 댓글 전체나 커뮤니티 합의는 근거로 쓰지 않았습니다. [Azure Databricks의 원본·검증 계층](https://learn.microsoft.com/en-us/azure/databricks/lakehouse/medallion)과 AWS Glue의 불량 레코드 식별·격리 설명을 비교해 실습을 설계했습니다.

[AWS 공식 문서에서 이 설계 살펴보기](https://docs.aws.amazon.com/glue/latest/dg/glue-data-quality.html)

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 터미널 A에서 포트 포워딩을 열어 두세요. 터미널 B는 같은 컴퓨터에서 사용합니다. 아래의 [실습 파일](labs/series/54-lake-quarantine.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장하세요. 실습은 실제 AWS 키를 받지 않고 `127.0.0.1:4566`의 Floci 2.6.0에서만 진행합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 54-lake-quarantine.py
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/54-lake-quarantine.py" "이번 실습의 실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 클라이언트와 한국 시각 기록" >}}

## 실제 호출과 결과 {#result}

[전체 실행 기록: 호출 직전 한국 시각, API 인자와 판정](labs/series/54-lake-quarantine.txt)에서 발췌했습니다. 고유한 자원 이름과 실행 시각은 달라집니다.

```text
[2026-12-11 13:21:15 KST] GET /_floci/health
observed: raw SHA256 0de2d38849df1bbdc960af8e67a53c79d4a8f4a4929358276d7606dfb92860ef rejected {"line": 2, "reason": "qty_not_positive_integer", "row": {"id": "b", "qty": -7}, "source": "raw/orders.jsonl"}
RESULT: raw sum=-2; validated sum=5; accepted=a,c; quarantine=b, raw line 2
PASS: original bytes intact; rejected row and reason read back separately from accepted rows
observed: 404
CLEAN: disposable bucket and its three objects removed
```

## 결과 읽기와 정리 {#cleanup}

수량 필드의 업무 규칙만 시험했습니다. JSON 파싱 실패나 파일 일부 유실은 다루지 않습니다. 같은 스크립트가 S3를 다시 읽었고, Glue·Spark 작업이나 Delta Lake를 띄우지 않았습니다. 세 객체가 원자적으로 동시에 게시되는 것도 아닙니다.

**이해 확인:** 정상 행 합계 5는 주문 전체의 확정 수량일까요? 아닙니다. 거절된 주문 b의 실제 수량을 고치기 전까지 5는 검증된 부분합입니다.

Floci 2.6.0 구현 문서: [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md)
