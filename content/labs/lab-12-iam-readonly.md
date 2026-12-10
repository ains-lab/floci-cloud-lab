---
title: "실습 12 · 읽기 전용 사용자가 원본을 지울 수 있을까?"
linkTitle: "실습 12 · 읽기 전용 사용자가 원본을 지울 수 있을까?"
description: 같은 사용자의 같은 사진에서 GetObject는 성공하고 DeleteObject는 실제로 거부되는지 확인합니다.
weight: 12
url: /lab-12-iam-readonly.html
---

같은 사용자의 같은 사진에서 GetObject는 성공하고 DeleteObject는 실제로 거부되는지 확인합니다.

## 무엇을 비교하나? {#flow}

1. 정책 집행을 켠 전용 VM에서 관리자 클라이언트가 합성 원본을 올립니다. 한 객체의 `s3:GetObject`만 허용하는 임시 사용자를 만듭니다.
2. 스크립트가 사용자 키를 메모리에서만 받아 별도 클라이언트를 만듭니다. 받은 본문을 원본 바이트와 비교한 뒤 같은 사용자가 같은 키의 삭제를 요청합니다.
3. 삭제가 `AccessDenied`로 거부된 뒤 관리자가 원본을 다시 읽습니다. 마지막에 관리자 권한으로 실습용 키·정책·사용자·객체·버킷을 정리합니다.

## 직접 따라 하기 {#run}

[실습 2의 일회용 Linux VM 준비 절차]({{< relref "lab-02-thumbnail.md#run" >}})를 사용합니다. **공유 클러스터의 연결이나 실제 AWS 계정에서는 실행하지 마세요.** 네트워크를 분리하기 전에 Python SDK와 아래 두 파일을 VM에 준비합니다. Floci를 시작하는 터미널과 실습 터미널 **양쪽에서** `export FLOCI_SERVICES_IAM_ENFORCEMENT_ENABLED=true`를 설정하세요. 클라이언트 쪽 변수는 오실행을 막는 표시일 뿐이므로 실제 거부 응답도 별도로 검사합니다. 이 실습에는 Lambda 함수 파일이 필요 없습니다. [공통 연결 파일](labs/series/floci_lab.py)과 [이번 실습 코드](labs/series/12-iam-readonly.py)를 같은 폴더에 각각 `floci_lab.py`와 `12-iam-readonly.py`로 저장합니다. Python 3의 가상환경에서 다음과 같이 실행하세요. 격리 환경이라면 SDK를 먼저 준비합니다.

```bash
python3 -m venv .venv
.venv/bin/pip install 'boto3==1.40.60'
.venv/bin/python 12-iam-readonly.py
```

## 실습에 사용한 스크립트 {#scripts}

첫 번째 파일은 직접 실행하는 코드이고, `floci_lab.py`는 옆에 두고 불러오는 공통 파일입니다. 파일명을 펼치면 전체 코드를 볼 수 있습니다.

{{< lab-script "series/12-iam-readonly.py" "이번 실습의 실행·검증 코드" >}}

{{< lab-script "series/floci_lab.py" "Floci 연결과 호출 시각 기록에 쓰는 공통 코드" >}}

## 실제 호출과 결과 {#result}

다음은 같은 실행에서 기록한 한국 시각(KST), SDK 메서드·인자, 확인한 값입니다. 매번 새 실습 이름을 쓰므로 그대로 입력할 필요는 없습니다. [전체 실행 기록](labs/series/12-iam-readonly.txt)

```text
[2026-12-11 05:32:22 KST] GET /_floci/health
Floci 2.6.0 UP; lab = photo-0580761d3d40
[2026-12-11 05:32:26 KST] create_bucket {"Bucket": "photo-0580761d3d40"}
[2026-12-11 05:32:26 KST] put_object {"Bucket": "photo-0580761d3d40", "Key": "photos/keep.txt", "Body": "b'synthetic-photo-reference'"}
[2026-12-11 05:32:26 KST] create_user {"UserName": "photo-0580761d3d40"}
[2026-12-11 05:32:26 KST] put_user_policy {"UserName": "photo-0580761d3d40", "PolicyName": "read-one", "PolicyDocument": "{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Action\": \"s3:GetObject\", \"Resource\": \"arn:aws:s3:::photo-0580761d3d40/photos/keep.txt\"}]}"}
[2026-12-11 05:32:26 KST] create_access_key {"UserName": "photo-0580761d3d40"}
[2026-12-11 05:32:26 KST] get_object {"Bucket": "photo-0580761d3d40", "Key": "photos/keep.txt"}
reader: original bytes match
[2026-12-11 05:32:27 KST] delete_object {"Bucket": "photo-0580761d3d40", "Key": "photos/keep.txt"}
observed: AccessDenied
[2026-12-11 05:32:27 KST] get_object {"Bucket": "photo-0580761d3d40", "Key": "photos/keep.txt"}
PASS: reader GET allowed, DELETE denied; administrator reread original bytes
[2026-12-11 05:32:27 KST] delete_access_key {"UserName": "photo-0580761d3d40", "AccessKeyId": "<handle>"}
[2026-12-11 05:32:27 KST] delete_user_policy {"UserName": "photo-0580761d3d40", "PolicyName": "read-one"}
[2026-12-11 05:32:27 KST] delete_user {"UserName": "photo-0580761d3d40"}
[2026-12-11 05:32:27 KST] delete_object {"Bucket": "photo-0580761d3d40", "Key": "photos/keep.txt"}
[2026-12-11 05:32:27 KST] delete_bucket {"Bucket": "photo-0580761d3d40"}
[2026-12-11 05:32:27 KST] get_user {"UserName": "photo-0580761d3d40"}
observed: NoSuchEntity
[2026-12-11 05:32:27 KST] head_bucket {"Bucket": "photo-0580761d3d40"}
observed: 404
CLEAN: temporary key and policy removed; user and bucket absent
```

## 정리와 해석 {#cleanup}

실습 3은 함수가 원본을 **읽지 못한** 경우입니다. 이번에는 사용자가 **읽을 수 있지만 삭제할 수 없는** 경우를 비교합니다. 실제 AWS 자격 증명을 입력하거나 공유 클러스터의 정책을 바꾸지 않습니다. `PASS`는 위 비교를 통과한 시점, `CLEAN`은 정리 확인 또는 읽기 전용 실습 종료 시점입니다.

Floci 2.6.0 구현 문서: [iam](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/iam.md) · [s3](https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/s3.md)
