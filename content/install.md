---
title: Kubernetes에 Floci 설치하고 첫 파일 읽기
linkTitle: Floci 설치 절차서
description: 전용 네임스페이스를 만드는 단계부터 AWS CLI로 파일 내용을 대조하는 단계까지, 실제 설치에 쓴 설정과 확인 결과를 따라갑니다.
weight: 3
---

**이 클러스터에는 이미 Floci 2.6.0이 설치돼 있습니다.** 써 보기만 하려면 [4단계: 내 컴퓨터에서 접속하기](#connect)로 바로 가세요. 새 실습 클러스터에 같은 구성을 만들 때만 1~3단계를 실행합니다. 실제 AWS 계정이나 키는 필요 없습니다.

[![AWS CLI 요청이 내 컴퓨터의 127.0.0.1:4566에서 kubectl 포트 포워딩을 거쳐 aws-lab의 Floci Pod로 전달된다.](images/install-access.png)](images/install-access.png)

**그림 1.** AWS CLI는 그대로 쓰되 요청을 받을 주소만 바꿉니다. `svc/floci`는 Kubernetes가 대상 Pod를 고를 때 쓰는 서비스 이름입니다. 포트 포워딩을 끄면 내 컴퓨터에서 들어가는 통로만 닫히고 Floci는 계속 실행됩니다. 그림을 누르면 원본 크기로 볼 수 있습니다.

**기록 읽는 법:** `bash` 블록은 따라 할 명령입니다. 그 아래 `$`로 시작하는 줄은 실제 실행한 명령이고, 바로 다음 줄은 터미널 출력입니다. `[날짜 시각 KST]`는 명령을 실행하기 **직전**에 찍었습니다. 직접 기록할 때도 명령 바로 앞에서 `TZ=Asia/Seoul date '+[%F %T %Z]'`를 실행하면 됩니다. 3단계에는 최초 설치 출력을, 나머지 단계에는 이미 설치된 환경에서 다시 확인한 출력을 실었습니다.

## 1. 설치할 클러스터와 설정 확인

준비물은 **Bash, Git, kubectl, Helm 3, curl, AWS CLI, Python 3**입니다. 이 기록에서 사용한 환경은 Kubernetes `v1.35.9`, Helm `v3.22.1`, AWS CLI `1.46.3`입니다. 설치자는 네임스페이스·네트워크 정책·워크로드·Helm 릴리스 기록을 만들 권한이 있어야 합니다. 네트워크 정책을 집행하는 플러그인이 있는지 먼저 확인하세요. 여기서는 Calico를 사용했습니다.

새 터미널에서 다음을 실행합니다. **출력된 컨텍스트가 설치할 클러스터인지 직접 확인**하세요. kubeconfig가 기본 경로에 없다면 `CFG`에 실제 파일 경로를 지정합니다. 이 문서의 `k`, `h`는 아래에서 선택한 대상을 계속 사용하기 위한 명령입니다.

```bash
set -eu
CFG=${KUBECONFIG:-$HOME/.kube/config}   # kubeconfig 파일 한 개
CTX=$(kubectl --kubeconfig "$CFG" config current-context)
printf '설치 대상: %s\n' "$CTX"
k() { kubectl --kubeconfig "$CFG" --context "$CTX" --request-timeout=15s "$@"; }
h() { helm --kubeconfig "$CFG" --kube-context "$CTX" "$@"; }
k get namespace aws-lab --ignore-not-found -o name
```

마지막 줄에 `namespace/aws-lab`이 나오면 **설치를 멈추세요.** 기존 공간에 정책을 덮어쓰지 않습니다. 이 실습 환경이라면 4단계로 갑니다. 권한 오류가 나면 네임스페이스가 없다는 뜻이 아닙니다.

**재확인 · 이미 설치된 클러스터에서는 이렇게 나옵니다.**

```text
[2026-12-11 01:32:16 KST]
$ k get namespace aws-lab -o name
namespace/aws-lab
```

이번 설치에 쓴 파일은 세 개입니다. 빈 작업 디렉터리에서 각각 같은 이름으로 저장하세요.

| 파일 | 하는 일 |
|---|---|
| [namespace.yaml](install/namespace.yaml) | 실습 전용 공간 `aws-lab`을 만들고 `restricted` Pod 보안 기준을 적용합니다. |
| [isolation.yaml](install/isolation.yaml) | 이 공간의 모든 Pod에 들어오고 나가는 일반 네트워크 트래픽을 기본 차단합니다. |
| [values.yaml](install/values.yaml) | Floci 이미지를 다이제스트로 고정하고 내부 서비스(`ClusterIP`)만 만듭니다. 영구 볼륨, 함수 실행용 Kubernetes 권한, Docker 소켓은 사용하지 않습니다. |

## 2. 설치 전에 만들어질 자원 확인

Helm 차트는 Kubernetes에 만들 자원을 적은 묶음입니다. 아래는 **아직 설치하지 않고** 공식 차트에 위 설정을 넣어 결과를 파일로 펼쳐 보는 단계입니다. 태그 이름만 믿지 않도록 설치 당시 커밋도 대조합니다.

```bash
git clone --depth 1 --branch 2.6.0 --filter=blob:none --sparse https://github.com/floci-io/floci.git upstream
git -C upstream sparse-checkout set charts/floci
test "$(git -C upstream rev-parse HEAD)" = c4c3208ee64cb3a24ebfa4f9a4daae183a712be6
CHART=upstream/charts/floci
helm lint "$CHART" --strict -f values.yaml
helm template floci "$CHART" -n aws-lab --skip-tests -f values.yaml > rendered.yaml
```

**재확인 · 차트 커밋과 문법 검사**

```text
[2026-12-11 01:32:17 KST]
$ git -C upstream rev-parse HEAD
c4c3208ee64cb3a24ebfa4f9a4daae183a712be6
[2026-12-11 01:32:17 KST]
$ helm lint upstream/charts/floci --strict -f values.yaml
==> Linting upstream/charts/floci

1 chart(s) linted, 0 chart(s) failed
```

**여기서 확인할 것:** `rendered.yaml`의 자원은 `Service/floci`와 `Deployment/floci` 두 개입니다. 서비스 포트는 `4566/TCP`, 컨테이너의 `automountServiceAccountToken` 설정은 Pod 사양에서 `false`입니다. `hostPath`, `LoadBalancer`, 권한을 부여하는 `RoleBinding`은 없어야 합니다. 다르면 설치하지 않습니다. [고정한 차트 원본](https://github.com/floci-io/floci/tree/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/charts/floci)에서 같은 내용을 확인할 수 있습니다.

## 3. 전용 공간을 만든 뒤 Floci 설치

네임스페이스와 차단 정책을 **Pod보다 먼저** 만듭니다. `create`는 같은 이름의 자원이 있으면 실패하므로 기존 자원을 덮어쓰지 않습니다. `--dry-run=server`는 실제 클러스터의 검사를 받되 자원을 저장하지 않습니다.

```bash
k create --dry-run=server -f namespace.yaml
k create -f namespace.yaml
k create --dry-run=server -f isolation.yaml
k create -f isolation.yaml
k create --dry-run=server -f rendered.yaml
h install floci "$CHART" -n aws-lab -f values.yaml --atomic --wait --timeout 5m --hide-notes
k -n aws-lab rollout status deployment/floci --timeout=2m
k -n aws-lab get deployment/floci service/floci
```

**최초 설치 출력(발췌) · 명령 직전 시각은 기록하지 않았습니다.** 아래 `LAST DEPLOYED`는 Helm이 표시한 배포 시각이지, 셸에서 명령을 시작한 시각이 아닙니다. 이 출력을 얻으려고 다시 설치하지 않았습니다.

```text
namespace/aws-lab created (server dry run)
namespace/aws-lab created
networkpolicy.networking.k8s.io/default-deny created (server dry run)
networkpolicy.networking.k8s.io/default-deny created
service/floci created (server dry run)
deployment.apps/floci created (server dry run)
NAME: floci
LAST DEPLOYED: Thu Dec 10 16:21:14 2026
NAMESPACE: aws-lab
STATUS: deployed
REVISION: 1
```

**재확인 · 실행 중인 Deployment와 Service**

```text
[2026-12-11 01:32:17 KST]
$ k -n aws-lab rollout status deployment/floci --timeout=30s
deployment "floci" successfully rolled out
[2026-12-11 01:32:17 KST]
$ k -n aws-lab get deploy/floci
NAME    READY   UP-TO-DATE   AVAILABLE   AGE
floci   1/1     1            1           11m
[2026-12-11 01:32:17 KST]
$ k -n aws-lab get svc/floci -o custom-columns=NAME:.metadata.name,TYPE:.spec.type,PORT:.spec.ports[0].port
NAME    TYPE        PORT
floci   ClusterIP   4566
```

**성공 기준:** Deployment의 `READY`가 `1/1`이고 Service의 `TYPE`이 `ClusterIP`입니다. 차트 버전은 `0.2.0`입니다. `helm list`의 `APP VERSION`은 차트의 기본값 `2.4.0`이므로, 실제 실행 버전은 4단계의 응답에서 확인합니다. 설치가 실패해 Helm이 릴리스를 되돌려도 먼저 만든 네임스페이스와 차단 정책은 남습니다.

## 4. 내 컴퓨터에서 접속하기 {#connect}

**터미널 A — 접속 통로 열기.** 클러스터 접근 권한과 `pods/portforward` 권한이 있는 컴퓨터에서 실행합니다. 컨텍스트를 보고 대상이 맞을 때만 다음 명령을 실행하세요. `Forwarding from 127.0.0.1:4566`이 나오면 창을 열어 둡니다.

```bash
CFG=${KUBECONFIG:-$HOME/.kube/config}
CTX=$(kubectl --kubeconfig "$CFG" config current-context)
printf '접속 대상: %s\n' "$CTX"
kubectl --kubeconfig "$CFG" --context "$CTX" -n aws-lab port-forward --address 127.0.0.1 svc/floci 4566:4566
```

**재확인 · 터미널 A의 첫 출력**

```text
[2026-12-11 01:32:24 KST]
$ kubectl --kubeconfig "$CFG" --context "$CTX" -n aws-lab port-forward --address 127.0.0.1 svc/floci 4566:4566
Forwarding from 127.0.0.1:4566 -> 4566
```

**터미널 B — 같은 컴퓨터에서 상태 읽기.** 아래 주소는 터미널 A를 실행한 컴퓨터 자신을 가리킵니다. GitHub Pages나 실제 AWS 주소가 아닙니다.

```bash
curl --noproxy '*' --max-time 10 -fsS -w '\nHTTP %{http_code}\n' http://127.0.0.1:4566/_floci/health
```

**재확인 · 터미널 B에서 응답 코드를 읽고 본문의 상태와 버전만 출력한 결과**

```text
[2026-12-11 01:32:41 KST]
$ curl --noproxy '*' --max-time 10 -fsS -o health.json -w 'HTTP %{http_code}\n' http://127.0.0.1:4566/_floci/health
HTTP 200
[2026-12-11 01:32:41 KST]
$ python3 -c 'import json; h=json.load(open("health.json")); print(h["status"], h["version"])'
UP 2.6.0
```

설치 직후 받은 응답은 **HTTP `200`, `status: UP`, `version: 2.6.0`**이었습니다. 이 결과만으로는 파일이 저장된다는 사실까지 알 수 없으므로 한 번 더 확인합니다.

## 5. 파일을 올리고 다시 읽기

[![검증 순서: Kubernetes에서 Pod 준비 1/1을 확인하고, HTTP 상태 확인에서 200을 받은 뒤, S3에서 돌려받은 파일을 원본과 비교한다.](images/install-checks.png)](images/install-checks.png)

**그림 2.** 왼쪽부터 ‘프로그램이 떴나?’, ‘요청에 응답하나?’, ‘실제로 내 파일을 돌려주나?’를 차례로 검사합니다.

터미널 B에서 실행합니다. `labaws`는 **가짜 키와 로컬 주소만** 쓰도록 묶은 AWS CLI 명령입니다. 기존 AWS 프로필을 불러오지 않으며 호출마다 `--endpoint-url`을 지정합니다. 버킷 이름과 임시 디렉터리를 새로 만들어 다른 실습 파일을 건드리지 않습니다.

```bash
set -eu
work=$(mktemp -d)
bucket=floci-check-$(python3 -c 'import uuid; print(uuid.uuid4().hex[:12])')
labaws() {
  env -i PATH="$PATH" HOME="$work" AWS_CONFIG_FILE=/dev/null AWS_SHARED_CREDENTIALS_FILE=/dev/null \
    AWS_ACCESS_KEY_ID=test AWS_SECRET_ACCESS_KEY=test AWS_EC2_METADATA_DISABLED=true \
    AWS_DEFAULT_REGION=us-east-1 AWS_PAGER='' aws --endpoint-url http://127.0.0.1:4566 "$@"
}
printf 'hello floci\n' > "$work/input.txt"
labaws s3api create-bucket --bucket "$bucket"
labaws s3api put-object --bucket "$bucket" --key hello.txt --body "$work/input.txt"
labaws s3api get-object --bucket "$bucket" --key hello.txt "$work/output.txt" --query ContentLength
cmp "$work/input.txt" "$work/output.txt"
printf '원본과 일치\n'
labaws sqs list-queues
```

**재확인 · 별도 임시 디렉터리에서 내 파일로 실행한 결과**

```text
[2026-12-11 01:32:41 KST]
$ labaws s3api create-bucket --bucket floci-check-1eef8754ac82
{
    "Location": "/floci-check-1eef8754ac82"
}
[2026-12-11 01:32:41 KST]
$ labaws s3api put-object --bucket floci-check-1eef8754ac82 --key hello.txt --body input.txt
{
    "ETag": "\"5d41071e084f4ff2d7a809e02a1c2fe5\"",
    "ChecksumCRC32": "PKMm8Q==",
    "ChecksumType": "FULL_OBJECT",
    "ServerSideEncryption": "AES256"
}
[2026-12-11 01:32:42 KST]
$ labaws s3api get-object --bucket floci-check-1eef8754ac82 --key hello.txt output.txt --query ContentLength
12
[2026-12-11 01:32:42 KST]
$ cmp input.txt output.txt
[2026-12-11 01:32:42 KST]
$ sha256sum input.txt output.txt
13d7ac0f88d45dfe0c55316d13277b23a8353b96aedaedb16f315b685fe33f3a  input.txt
13d7ac0f88d45dfe0c55316d13277b23a8353b96aedaedb16f315b685fe33f3a  output.txt
[2026-12-11 01:32:42 KST]
$ labaws sqs list-queues --queue-name-prefix floci-check-1eef8754ac82
{
    "QueueUrls": []
}
```

`get-object`가 출력한 `12`는 내려받은 바이트 수입니다. `cmp`는 같으면 아무것도 출력하지 않습니다. `sha256sum`이 출력한 두 줄의 해시도 같습니다. 버킷 이름은 실행할 때마다 달라집니다. 마지막 조회에서는 이번 실습 이름으로 시작하는 큐가 없어 `QueueUrls`가 비어 있습니다. SQS가 요청에 응답했다는 뜻이지 S3 업로드 알림이 전달됐다는 뜻은 아닙니다.

## 6. 내 샘플만 지우고 연결 닫기

같은 터미널 B에서 실행하세요. 먼저 객체를 지워야 빈 버킷을 지울 수 있습니다. 마지막 조회에서 `0`이 나오면 방금 만든 버킷은 남아 있지 않습니다.

```bash
labaws s3api delete-object --bucket "$bucket" --key hello.txt
labaws s3api delete-bucket --bucket "$bucket"
labaws s3api list-buckets --query "length(Buckets[?Name=='$bucket'])" --output text
rm -- "$work/input.txt" "$work/output.txt"
```

**재확인 · 삭제 후 이번 버킷만 세었을 때**

```text
[2026-12-11 01:32:43 KST]
$ labaws s3api delete-object --bucket floci-check-1eef8754ac82 --key hello.txt
[2026-12-11 01:32:43 KST]
$ labaws s3api delete-bucket --bucket floci-check-1eef8754ac82
[2026-12-11 01:32:44 KST]
$ labaws s3api list-buckets --query 'length(Buckets[?Name=='"'"'floci-check-1eef8754ac82'"'"'])' --output text
0
```

두 삭제 명령 모두 성공했지만 출력은 비어 있었습니다. 마지막 `0`은 전체 버킷 수가 아니라 방금 사용한 이름과 일치하는 버킷 수입니다.

터미널 A에서 **Ctrl+C**를 눌러 포트 포워딩을 닫습니다. 설치 검증에서도 샘플 버킷 삭제를 확인하고 통로를 닫았습니다. **공용 실습용 Floci 자체는 그대로 두었습니다.** 이 구성에는 영구 볼륨이 없으므로 Pod가 교체되면 실습 데이터는 사라질 수 있습니다. 보관할 파일은 넣지 마세요.

## 막혔을 때 어디부터 볼까?

| 보이는 증상 | 먼저 확인할 것 |
|---|---|
| Pod가 `1/1`이 되지 않음 | `k -n aws-lab get events --sort-by=.lastTimestamp`로 이미지 다운로드나 자원 부족 메시지를 확인합니다. 보안 기준을 끄지 않습니다. |
| 포트 열기에서 `address already in use` | 내 컴퓨터의 4566번을 다른 프로그램이 쓰고 있습니다. 누가 사용 중인지 확인한 뒤 빈 포트로 열고, `curl`과 `labaws`의 로컬 포트도 함께 바꾸세요. |
| `curl` 연결 거부 또는 `Forbidden` | 연결 거부라면 같은 컴퓨터의 터미널 A가 열려 있는지, `Forbidden`이라면 대상 네임스페이스의 포트 포워딩 권한이 있는지 확인합니다. |

**별도 클러스터에서 설치 전체를 철거할 때만:** 대상과 소유자를 다시 확인한 뒤 1단계 터미널에서 `h uninstall floci -n aws-lab`을 실행합니다. 앱과 임시 데이터가 제거됩니다. 네임스페이스와 정책은 Helm 소유가 아니므로 남습니다. 다른 자원이 없는지 확인하기 전에는 네임스페이스를 지우지 마세요.

이어서 [실습 1 · S3 업로드 알림을 SQS에서 확인하기]({{< relref "lab-01-s3-sqs.md" >}})를 진행하세요.
