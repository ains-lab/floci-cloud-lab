---
title: "실습 74 · 고가용성 웹·커머스: DB가 바뀌는 동안 주문은 남을까?"
description: "같은 상점 주소로 정적 파일과 주문을 요청합니다. 작업자가 늘어날 때, 주 DB가 멈출 때, 세션과 주문 행이 어디에 남는지 확인합니다."
weight: 74
url: /lab-74-ha-checkout.html
---

같은 상점 주소로 정적 파일과 주문을 요청합니다. 작업자가 늘어날 때, 주 DB가 멈출 때, 세션과 주문 행이 어디에 남는지 확인합니다.

![로컬 상점 실행 경로: Floci 주소 조회, 엣지 캐시·차단, HTTP 분산, 앱 확장, Redis와 복제 PostgreSQL](labs/series/74-ha-checkout.svg)

## 한 장으로 보는 주문 경로 {#flow}

쇼핑몰 첫 화면과 주문 API는 같은 도메인을 쓰지만 캐시 규칙은 달라야 합니다. 같은 이미지는 엣지에서 돌려줘도 됩니다. 반면 `POST /orders/101`은 DB가 쓰기를 받아들인 다음에만 성공으로 응답해야 합니다. 이번 실습은 정상 주문, 여섯 건의 동시 주문, DB가 교체되는 동안의 주문을 차례로 보냅니다.

| 구간 | AWS에서의 구성 | 이번에 실제로 통과하는 경로 |
|---|---|---|
| 주소·입구 | Route 53 별칭 → CloudFront. AWS WAF 웹 ACL을 배포에 연결 | Floci Route 53에 A 레코드를 만들고 **API에서 읽은 주소**로 HTTP 요청. 로컬 엣지가 호스트와 차단 표시를 검사합니다. 공용 DNS 질의나 AWS WAF 호출은 아닙니다. |
| 정적·동적 분기 | `/assets/*`는 CDN 캐시, `/orders/*`는 캐시 없이 ALB로 전달 | 정적 파일의 첫 요청만 원본에 갑니다. 주문은 매번 별도 HTTP 분산기로 보냅니다. 차단 대조군은 주문 행이 생기지 않아야 합니다. |
| 앱·확장 | 서로 다른 AZ의 EC2 Auto Scaling 그룹과 ALB 대상 그룹 | 루프백 HTTP 작업자 A1·B1이 주문을 나눠 받습니다. 처리 중 요청이 3개 이상이면 B2 리스너를 한 개 더 띄워 실제 요청을 분배합니다. |
| 주문·세션 | RDS PostgreSQL Multi-AZ + ElastiCache for Redis OSS 또는 Valkey | PostgreSQL 주 서버와 물리 복제 대기 서버는 **서로 다른 컨테이너**입니다. 공유 Redis에서 장바구니 세션을 확인하고, 첫 주문 조회만 DB에서 읽어 60초 캐시에 넣습니다. |

### 무엇을 대조할까?

1. **입구에서 멈춘 주문:** `X-Lab-Block: yes`를 붙인 합성 주문은 `403`이고 주문 테이블은 비어 있어야 합니다. `/assets/shop` 두 번의 응답은 `MISS → HIT`, 원본 호출은 한 번입니다. 차단 표시는 수업용 규칙이지 운영 인증 수단이 아닙니다.
2. **읽기와 쓰기:** 주문 `101`의 수량 `2`를 저장한 뒤 같은 ID를 두 번 읽습니다. 첫 응답의 출처는 `db`, 두 번째는 `redis`여야 합니다. 주문 쓰기는 엣지 캐시로 보내지 않습니다.
3. **동시 주문:** `201`~`206` 여섯 ID를 동시에 제출합니다. 한도가 올라간 설정만 읽지 않고 실제 작업자 수, HTTP `201` 수, 대기 DB의 복제 행 수를 확인합니다.
4. **장애 중 주문:** A1을 분산기에서 제외하고 기존 주 DB 컨테이너를 멈춥니다. `301` 쓰기의 첫 `503`을 확인한 뒤 **기존 주 DB가 정지했을 때만** 로컬 복구 코드가 `pg_promote()`를 호출합니다. 같은 ID로 재시도해 최초 `201`까지 걸린 시간과 최종 행을 비교합니다. 마지막에는 살아남은 B 작업자로 `101`을 다시 읽어 동일한 장바구니가 있는지 확인합니다.

## AWS에서 같은 판정을 하려면 {#aws}

- Route 53에서 상점 도메인을 CloudFront로 연결하고 인증서를 지정합니다. CloudFront에 웹 ACL을 연결한 뒤 정적 경로와 주문 경로의 캐시 정책을 분리합니다. 주문에 필요한 인증 정보는 원본에 전달하되 사용자별 응답을 공유 캐시에 넣지 않습니다. 원본 ALB로 직접 우회하지 못하도록 접근을 제한합니다. [CloudFront와 WAF 연결](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-awswaf.html)
- ALB 대상 그룹의 상태 검사 경로를 정하고 두 AZ의 앱 서브넷을 Auto Scaling 그룹에 넣습니다. 앱 → DB·캐시 연결만 허용합니다. `ALBRequestCountPerTarget` 등에 대한 목표 추적 정책을 적용한 뒤 **새 인스턴스가 Healthy가 된 시점**과 주문 응답을 함께 봅니다. [목표 추적 조정](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-target-tracking.html)
- RDS Multi-AZ DB 인스턴스의 쓰기 엔드포인트를 사용하고 재연결·재시도에 상한을 둡니다. 비운영 환경에서 장애 조치를 수행하고 첫 실패와 첫 성공뿐 아니라 장애 전에 성공으로 응답한 주문 ID 전부가 남았는지 비교합니다. 캐시와 세션의 가용성은 DB와 별도입니다. 운영 캐시도 Multi-AZ·자동 장애 조치와 세션 만료 정책을 따로 설계합니다. [RDS 장애 조치 시 앱 동작](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZ.Failover.html)

**측정의 경계:** 이 실행은 한 호스트에서 A1과 주 DB를 내립니다. 두 실제 AZ의 동시 장애, CloudFront 엣지 전파, AWS 상태 검사·확장 지연, Redis 자체 장애는 시험하지 않습니다. PostgreSQL은 비동기 물리 복제이며 이번에는 장애 전 7행의 복제를 기다렸습니다. RDS Multi-AZ의 동기 복제 보장과 같지 않습니다. 복구 시간은 `docker stop`이 끝난 직후부터 **같은 주문의 첫 성공 응답**까지의 로컬 표본입니다. 아래 `503`은 고가용성 구성에서도 재시도가 필요한 이유입니다.

## 준비물과 정리 {#cleanup}

Floci 외에 로컬 Linux Docker 엔진(검증 환경 `linux/amd64`)과 컨테이너 실행 권한이 필요합니다. 최초 실행 때 digest로 고정한 PostgreSQL 17과 Redis 8 이미지를 가져올 수 있습니다. Docker에 호스트 디렉터리나 소켓을 마운트하지 않고 포트도 공개하지 않습니다. 세 컨테이너와 내부 네트워크, Floci DNS 레코드·영역은 실행마다 새 이름을 사용하고 종료 시 삭제합니다. 다운로드한 이미지는 재실행을 위해 남습니다. 프로세스를 강제 종료했다면 로그의 `lab =` 이름과 일치하는 자원만 확인하세요.

## 직접 따라 하기 {#run}

[Floci 연결 방법]({{< relref "install.md#connect" >}})대로 `127.0.0.1:4566` 포트 포워딩을 열어 두세요. 아래 [실습 파일](labs/series/74-ha-checkout.py)과 [공통 파일](labs/series/floci_lab.py)을 같은 폴더에 저장합니다. 실제 AWS 계정이나 키는 쓰지 않습니다.


```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 74-ha-checkout.py
```

## 실제 호출과 결과 {#result}

[호출 전 한국 시각을 포함한 전체 실행 기록](labs/series/74-ha-checkout.txt)입니다. 아래는 같은 실행의 판정 줄입니다. 실행별 이름과 시간은 달라집니다.

```text
[2026-12-12 03:49:44 KST] GET /_floci/health
RESULT: static MISS/HIT, origin_reads=1; blocked 403, rows=0; order 101 qty=2 from db then redis
RESULT: workers 2 -> 3; burst HTTP 201 = 6/6; peak in-flight = 6 ; standby rows before cut = 7
RESULT: post-fence order 301 attempts=[503, 503, 201]; first HTTP 201 after 0.436s; redis session on B2; writer rows=8
PASS: acknowledged orders present on promoted PostgreSQL; retried order appears once; same basket from surviving worker
CLEAN: zone, private network and three labeled containers absent; loopback HTTP listeners closed
```

## 실습에 사용한 스크립트 {#scripts}

{{< lab-script "series/74-ha-checkout.py" "실행·검증·정리 코드" >}}

{{< lab-script "series/floci_lab.py" "로컬 클라이언트와 한국 시각 기록" >}}
