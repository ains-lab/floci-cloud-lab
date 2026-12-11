---
title: "실습 76 · 데이터 분석·BI: 주문 원본에서 지역별 매출 대시보드까지"
description: "같은 주문 배치를 Raw·Processed·Curated 세 단계로 나눕니다. 카탈로그가 가리키는 파일을 집계하고 중복·오류를 뺀 금액이 대시보드와 일치하는지 확인합니다."
weight: 76
url: /lab-76-lake-to-dashboard.html
---

같은 주문 배치를 Raw·Processed·Curated 세 단계로 나눕니다. 카탈로그가 가리키는 파일을 집계하고 중복·오류를 뺀 금액이 대시보드와 일치하는지 확인합니다.

![주문 CSV를 S3의 원본·정제·분석용 데이터로 변환하고 Glue의 위치로 SQL을 실행한 뒤 HTML 차트와 합계를 대조하는 경로](labs/series/76-lake-to-dashboard.svg)

[실제 실행으로 만든 지역별 매출 대시보드 열기](labs/series/76-sales-dashboard.html)

서울 매출 39,000원은 주문 두 건에서 나옵니다. `A101`은 12,000원짜리 2개, `A103`은 5,000원짜리 3개입니다. 부산 주문 `A102`는 원본에 두 번 들어 있지만 한 번만 계산해야 합니다. 파일을 내려받아 브라우저로 열면 지역별 막대와 주문 건수, 원 단위 금액을 함께 볼 수 있습니다. HTML을 열 때 서버, 자바스크립트, AWS 계정은 필요 없습니다.

## 어떤 바이트를 읽었나 {#flow}

| 단계 | 이번 실행에서 쓰고 다시 읽는 대상 | 확인할 것 |
|---|---|---|
| 수집 | S3 `raw/<SHA-256>.csv` | 합성 주문 7행을 `If-None-Match: *`로 저장합니다. 같은 키에 다른 바이트를 쓰려는 조건부 요청은 `PreconditionFailed`여야 합니다. 수집 직후와 대시보드 작성 뒤 원본을 읽어 SHA-256을 비교합니다. |
| 정제 | `processed/orders.jsonl`, `rejects/audit.jsonl` | 주문 ID별 첫 정상 주문을 남기고 수량과 단가를 정수로 바꿉니다. 헤더를 포함해 7번 줄 `A102`는 중복, 8번 줄 `A106`은 수량 −1이라 제외합니다. 제외 파일에는 원래 행과 사유가 남습니다. 반품은 다루지 않습니다. |
| 분석용 저장 | 정제 파일을 읽어 `curated/sales.jsonl` 작성 | 주문당 한 행, `revenue_krw = qty × unit_krw`. 같은 주문을 다시 더하지 않도록 분석 경로에는 원본·제외·중간 파일을 넣지 않습니다. |
| 카탈로그와 SQL | Glue `CreateDatabase → CreateTable → GetTable`; 새 DB의 외부 테이블 `sales` | 스키마는 `order_id string, region string, revenue_krw bigint`, `Location`은 이 실행의 `s3://<bucket>/curated/`입니다. 이 DB를 지정해 Athena에 아래 SQL을 제출합니다. 대체 엔진은 `GetTable`이 돌려준 위치에서 객체를 열고 반환된 열 순서와 형식으로 SQLite 테이블을 채웁니다. |
| 시각화 | S3 `dashboard/76-sales-dashboard.html` → 로컬 HTML | SQL 결과로 막대 길이와 표를 만듭니다. S3에서 읽은 HTML의 **실제로 보이는** 지역·주문·금액·합계 셀을 파싱하고 배치 해시도 확인합니다. S3 사본을 정리한 뒤 검증한 바이트를 로컬에 저장합니다. 공개 버킷이나 호스팅을 쓰지 않습니다. |

```sql
SELECT region, COUNT(*) AS orders, SUM(revenue_krw) AS revenue_krw
FROM sales
GROUP BY region
ORDER BY revenue_krw DESC, region;
```

## 원본 주문과 집계값 대조 {#reconcile}

| 지역 | 원본에서 확인할 주문 | SQL 주문 수 | HTML 매출 |
|---|---|---:|---:|
| 서울 | A101, A103 | 2 | 39,000원 |
| 부산 | A102, A105 | 2 | 27,000원 |
| 대전 | A104 | 1 | 9,000원 |
| **합계** | **유효한 주문 ID 다섯 개** | **5** | **75,000원** |

행 수는 `7 = 정상 5 + 중복 1 + 수량 오류 1`입니다. 제외하기 전 모든 행의 수량×단가 합은 86,000원입니다. 여기서 중복 18,000원과 오류 행의 금액 −7,000원을 각각 빼면 **75,000원**입니다. 코드의 독립 대조표는 이 예제에서 결제 대상으로 정한 다섯 ID를 원본에서 찾아 지역별 금액을 다시 계산합니다. SQL 결과나 HTML 숫자를 정답으로 복사하지 않습니다.

로컬 검증에서 Athena 쿼리는 `FAILED`, `DataScannedInBytes: 0`이었습니다. 상태 사유는 Docker 데몬에 연결할 수 없다는 것이었습니다. 소켓을 연결하지 않고, **SQLite가 Glue 위치의 S3 객체 313바이트(5행)를 읽어 같은 SQL을 실행**했습니다. `RESULT:`에는 지역별 원본 대조값·엔진 결과와 HTML 합계가 함께 찍힙니다. `SUCCEEDED`만으로 Athena가 데이터를 읽었다고 보지 않습니다. 스캔량이 양수인 Athena 결과가 원본과 다르면 SQLite로 덮지 않고 실패합니다.

이번 원본 SHA-256은 `eb291a06153de114f9d304cba1f068d7c39ec435c48c2203a2effb7882f4895a`입니다. 표와 원본이 같은 배치인지 대조할 때 HTML 하단과 `RESULT:`에서 이 값을 찾으세요. `PASS:`는 지역별 값과 전체 합계가 일치했다는 뜻입니다. `CLEAN:`은 이번 실행 전용 테이블·DB·작업 그룹·S3 객체와 버킷을 지우고, 버킷 조회 `404`와 카탈로그·작업 그룹 조회의 부재 응답까지 확인한 뒤에만 나옵니다. 로컬 HTML과 로그는 정리 대상이 아닙니다.

## 실제 AWS에서 옮기는 순서 {#aws}

[Glue Data Catalog와 Athena 연결](https://docs.aws.amazon.com/athena/latest/ug/data-sources-glue.html) · [Athena 집계를 QuickSight 데이터 세트로 연결](https://docs.aws.amazon.com/quicksight/latest/user/create-a-data-set-athena.html)

다음은 운영 배포 절차이며 이번 실습에서 실행한 항목이 아닙니다. 실습 스크립트의 엔드포인트나 테스트 키를 바꿔 운영에 쓰지 마세요.

1. **저장소와 권한을 먼저 나눕니다.** 같은 리전에 비공개 S3 원본·처리·쿼리 결과 경로와 Glue DB를 준비합니다. 원본 수집 역할은 조건부 쓰기만 허용하고, Glue 작업 역할에는 원본 읽기 및 처리·제외 경로 쓰기, 필요한 Catalog·CloudWatch Logs 권한만 줍니다. 역할의 신뢰 주체는 `glue.amazonaws.com`입니다. SSE-KMS를 쓰면 역할과 키 정책을 함께 확인합니다. 규정상 변경 불가 보존이 필요하면 버전 관리와 S3 Object Lock 보존 모드를 별도로 설계합니다. 실습의 조건부 쓰기와 해시는 관리자 삭제를 막는 보존 정책이 아닙니다.
2. **Glue ETL 작업을 배포합니다.** Glue Studio나 Glue ETL 스크립트에서 원본 CSV를 읽고, 배치 ID와 원본 행 식별자를 보존한 채 수량·단가 검사와 주문 ID 중복 처리를 구현합니다. 실행 순서가 달라져도 같은 행이 남도록 원본 순번으로 우선순위를 정합니다. 제외 행과 사유를 따로 쓰고, 분석용 주문은 매출을 정수로 계산해 `curated/`에 저장합니다. 작업 완료 상태와 로그, S3 파일, `입력 = 채택 + 중복 + 오류`를 함께 확인합니다. 같은 배치를 재실행해도 두 번 발행되지 않아야 합니다. 이 예제는 로컬 Python ETL이며 관리형 Glue 작업 시간·분산 처리·재시도는 검증하지 않습니다.
3. **Athena의 읽기 범위를 확인합니다.** JSON Lines면 실습처럼 JSON SerDe 외부 테이블을 만들고, Parquet로 바꾸면 형식과 스키마도 함께 바꿉니다. 크롤러를 쓸 때는 분석 경로만 지정합니다. `GetTable`의 열과 `Location`을 확인한 뒤, 전용 Athena 작업 그룹에 암호화된 결과 경로와 스캔 한도를 설정합니다. 조회 역할에 Athena 실행/결과 조회, Glue 메타데이터 읽기, S3 데이터 읽기·결과 쓰기 권한을 줍니다. Lake Formation으로 관리하면 해당 DB·테이블 접근 권한도 필요합니다. 결과 재사용을 끈 상태에서 한 배치만 대상으로 위 쿼리를 실행해 실행 ID, 스캔 바이트, 세 지역 값, 결과 객체를 대조합니다. 여러 배치를 함께 저장한다면 배치 열/파티션과 필터를 먼저 추가하세요.
4. **QuickSight에서 숫자를 다시 읽습니다.** 같은 리전에서 QuickSight 구독과 작성자 권한을 준비합니다. 관리자 설정에서 Athena와 필요한 S3 버킷(쿼리 결과 포함)에 서비스 역할의 접근을 허용합니다. KMS/Lake Formation 사용 시 그 역할의 권한도 확인합니다. Athena 데이터 소스에서 작업 그룹·카탈로그·DB를 고르고 위 SQL을 사용자 지정 SQL 데이터 세트로 등록합니다. 직접 쿼리를 쓰거나 SPICE로 가져온 뒤 수집 성공 시각을 확인합니다. 분석 화면에서 `region`을 축으로, `sum(revenue_krw)`를 막대 값으로 두고 표에는 `sum(orders)`와 `sum(revenue_krw)`를 표시합니다. 이미 지역별로 묶은 행을 다시 `count`하면 지역마다 주문이 한 건으로 보입니다. 같은 배치 필터에서 5건·75,000원인지 확인한 뒤에만 대시보드를 승인된 독자에게 공유합니다.

AWS에서는 Glue 작업 실행, Athena 스캔, S3 저장, QuickSight 사용자와 SPICE에 비용이 생길 수 있습니다. 시험 뒤에는 공유를 해제하고 대시보드·분석·데이터 세트·작업·테이블·결과 파일을 정리하되, 보존 대상 원본은 정책대로 둡니다. 이 HTML은 QuickSight 화면 캡처가 아니며 이번 로컬 실행으로 AWS 권한, 요금, 대시보드 새로 고침까지 확인한 것은 아닙니다.

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 `127.0.0.1:4566` 포트 포워딩을 열어 두세요. 아래 [실습 파일](labs/series/76-lake-to-dashboard.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장합니다. 실제 AWS 계정이나 키는 쓰지 않습니다.


```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 76-lake-to-dashboard.py
```

실행한 폴더에 `76-sales-dashboard.html`이 생깁니다. 이미 같은 이름의 다른 파일이 있으면 덮어쓰지 않습니다. 빈 폴더에서 다시 실행하세요.

## 실제 호출과 결과 {#result}

[호출 전 한국 시각을 포함한 전체 실행 기록](labs/series/76-lake-to-dashboard.txt)입니다. 아래는 같은 실행의 판정 줄입니다. 실행별 이름과 시간은 달라집니다.

```text
[2026-12-12 04:02:35 KST] GET /_floci/health
RESULT: [2026-12-12 04:02:35 KST] raw sha256 (ingest = after ETL): eb291a06153de114f9d304cba1f068d7c39ec435c48c2203a2effb7882f4895a
RESULT: [2026-12-12 04:02:35 KST] raw invoice control = [('서울', 2, 39000), ('부산', 2, 27000), ('대전', 1, 9000)] ; SQLite = [('서울', 2, 39000), ('부산', 2, 27000), ('대전', 1, 9000)] ; HTML orders/KRW = [5, 75000]
RESULT: [2026-12-12 04:02:35 KST] HTML 76-sales-dashboard.html
PASS: [2026-12-12 04:02:35 KST] raw invoice ledger, SQL groups and visible HTML rows/total match for the same batch
CLEAN: [2026-12-12 04:02:35 KST] bucket (including dashboard and query output), catalog table/database and workgroup absent
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/76-lake-to-dashboard.py" "실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "로컬 클라이언트와 한국 시각 기록" >}}
