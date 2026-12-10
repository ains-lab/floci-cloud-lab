#!/usr/bin/env bash
# 기존 Floci 2.6.0의 루프백 포트 포워딩에서만 실행합니다.
set -euo pipefail
umask 077
work=$(mktemp -d); cd "$work"
run() { TZ=Asia/Seoul date '+[%F %T %Z]' >&2; printf '$' >&2; printf ' %q' "$@" >&2; printf '\n' >&2; "$@"; }
labaws() { env -i PATH="$PATH" HOME="$work" AWS_CONFIG_FILE=/dev/null AWS_SHARED_CREDENTIALS_FILE=/dev/null AWS_ACCESS_KEY_ID=test AWS_SECRET_ACCESS_KEY=test AWS_EC2_METADATA_DISABLED=true AWS_DEFAULT_REGION=us-east-1 AWS_PAGER='' aws --endpoint-url http://127.0.0.1:4566 --cli-connect-timeout 5 --cli-read-timeout 15 "$@"; }
# 1. 대상 확인, 매 실행마다 새 이름과 테스트 이미지 준비
run curl --noproxy '*' -fsS --max-time 5 http://127.0.0.1:4566/_floci/health | jq -e '{status,version} | select(.status=="UP" and .version=="2.6.0")'
id=$(python3 -c 'import uuid; print(uuid.uuid4().hex[:16])'); bucket=floci-photo-$id; queue=floci-events-$id; key=photos/$id.svg
printf '%s\n' '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 60"><rect width="100" height="60" fill="skyblue"/><circle cx="73" cy="17" r="10" fill="gold"/><path d="M0 60L35 20l30 40Z" fill="seagreen"/></svg>' > photo.svg
# 충돌이면 중단. 같은 이름의 기존 버킷·큐는 재사용하지 않습니다.
bucket_count() { labaws s3api list-buckets --query "length(Buckets[?Name=='$bucket'])" --output text; }
queue_count() { labaws sqs list-queues --queue-name-prefix "$queue" --output json | jq --arg q "$queue" '[.QueueUrls[]? | select((split("/")|last)==$q)] | length'; }
[[ $(run bucket_count) == 0 && $(run queue_count) == 0 ]]
b=0; q=0; obj=0
cleanup() {
  if (( obj )); then run labaws s3api delete-object --bucket "$bucket" --key "$key" || return 1; obj=0; fi
  if (( b )); then run labaws s3api delete-bucket --bucket "$bucket" || return 1; b=0; fi
  if (( q )); then run labaws sqs delete-queue --queue-url "$url" || return 1; q=0; fi
}
trap 'rc=$?; cleanup || rc=1; rm -f -- photo.svg copy.svg notification.json messages.json receipt.txt; cd /; rmdir -- "$work" || rc=1; exit "$rc"' EXIT
# 2. 큐를 만들고 ARN을 버킷 알림의 목적지로 지정
run labaws s3api create-bucket --bucket "$bucket"; b=1
url=$(run labaws sqs create-queue --queue-name "$queue" --query QueueUrl --output text); q=1
arn=$(run labaws sqs get-queue-attributes --queue-url "$url" --attribute-names QueueArn --query Attributes.QueueArn --output text)
jq -n --arg arn "$arn" '{QueueConfigurations:[{Id:"photo-put",QueueArn:$arn,Events:["s3:ObjectCreated:Put"]}]}' > notification.json
run labaws s3api put-bucket-notification-configuration --bucket "$bucket" --notification-configuration file://notification.json
run labaws s3api get-bucket-notification-configuration --bucket "$bucket" | jq -e --arg arn "$arn" '.QueueConfigurations[] | select(.QueueArn==$arn and (.Events|index("s3:ObjectCreated:Put")))'
# 3. 이미지를 업로드한 뒤 다운로드한 파일과 비교
run labaws s3api put-object --bucket "$bucket" --key "$key" --body photo.svg --content-type image/svg+xml; obj=1
run labaws s3api get-object --bucket "$bucket" --key "$key" copy.svg --query ContentLength --output text
run cmp photo.svg copy.svg; run sha256sum photo.svg copy.svg
# 4. S3가 보낸 객체 생성 메시지만 통과시킵니다. 수신 핸들은 출력하지 않습니다.
match_event() {
  python3 - "$bucket" "$key" <<'PY'
import json,sys
from pathlib import Path
from urllib.parse import unquote_plus
bucket,key=sys.argv[1:]
for m in json.loads(Path('messages.json').read_text()).get('Messages',[]):
    body=json.loads(m['Body'])
    if body.get('Event')=='s3:TestEvent': print('s3:TestEvent: skip'); continue
    for r in body.get('Records',[]):
        s=r['s3']; observed=(r['eventSource'],r['eventName'],s['bucket']['name'],unquote_plus(s['object']['key']))
        if observed==('aws:s3','ObjectCreated:Put',bucket,key):
            for label,value in zip(('source','event','bucket','key'),observed): print(f'{label}={value}')
            Path('receipt.txt').write_text(m['ReceiptHandle']); print('PASS: bucket + key match'); sys.exit(0)
sys.exit(2)
PY
}
for attempt in 1 2 3 4 5; do
  run labaws sqs receive-message --queue-url "$url" --max-number-of-messages 10 --wait-time-seconds 2 --output json > messages.json
  if run match_event; then break; else rc=$?; [[ $rc == 2 ]] || exit "$rc"; fi
done
[[ -s receipt.txt ]] || { printf 'FAIL: matching event not received\n' >&2; exit 1; }
run labaws sqs delete-message --queue-url "$url" --receipt-handle file://receipt.txt
# 5. 이번 실행의 자원만 삭제하고 남은 수를 각각 조회
cleanup
nb=$(run bucket_count); nq=$(run queue_count); printf 'remaining bucket=%s queue=%s\n' "$nb" "$nq"; [[ $nb == 0 && $nq == 0 ]]
