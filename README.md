# Floci 클라우드 실습 노트

[전체 조망](https://ains-lab.github.io/floci-cloud-lab/) · [클라우드 역할](https://ains-lab.github.io/floci-cloud-lab/cloud-map.html) · [AWS 실습 범위](https://ains-lab.github.io/floci-cloud-lab/aws-lab-scope.html) · [설치와 접속](https://ains-lab.github.io/floci-cloud-lab/install.html) · [실습](https://ains-lab.github.io/floci-cloud-lab/labs/) · [2.6.0 지원 목록 146개](https://ains-lab.github.io/floci-cloud-lab/aws-service-catalog.html) · [리소스·API 가이드 148개](https://ains-lab.github.io/floci-cloud-lab/resources/) · [구축 기록](https://ains-lab.github.io/floci-cloud-lab/build-log.html)

Kubernetes 위에 Floci를 설치하고, 사진 처리 예제를 따라 클라우드의 여덟 가지 역할을 배우는 프로젝트입니다. 완료·다음 작업·예정은 구분해 기록합니다.

[실습 목록](https://ains-lab.github.io/floci-cloud-lab/labs/) → [실습 1 · S3 이미지 업로드 → SQS 알림 받기](https://ains-lab.github.io/floci-cloud-lab/lab-01-s3-sqs.html)

→ [실습 2 · Lambda 썸네일](https://ains-lab.github.io/floci-cloud-lab/lab-02-thumbnail.html) → [실습 3 · 권한 거부와 재처리](https://ains-lab.github.io/floci-cloud-lab/lab-03-retry.html)

[후속 실습 4~12 목록](https://ains-lab.github.io/floci-cloud-lab/labs/): DynamoDB 상태, SNS/SQS, EventBridge, API Gateway, SSM/Logs, CloudFormation, 태그·모의 비용, 관리 API·고정 응답, IAM 읽기 전용 사용자. 1·4~11편은 Kubernetes의 Floci에서, 2·3·12편은 IAM 정책 집행을 켠 별도 일회용 VM에서 확인했습니다.

[서비스 조합 실습 13~16](https://ains-lab.github.io/floci-cloud-lab/#사진-앱에서-서비스를-함께-쓰는-네-가지-이유): 중복 작업 기록, 검수 경로 분기, 로그 배치 보관, 게시 버전 되돌리기. 각 편에 실행 코드와 KST 호출 기록이 있습니다.

[서비스 조합과 운영](https://ains-lab.github.io/floci-cloud-lab/labs/#operations) · [아키텍처 패턴](https://ains-lab.github.io/floci-cloud-lab/labs/#patterns) · [분야별 사례와 AI](https://ains-lab.github.io/floci-cloud-lab/labs/#cases) · [Associate 시험 대비](https://ains-lab.github.io/floci-cloud-lab/labs/#exam) · [Professional 시험 대비(SAP-C03)](https://ains-lab.github.io/floci-cloud-lab/sap-c03.html) · [통합 실습](https://ains-lab.github.io/floci-cloud-lab/labs/#projects) · [멀티클라우드 보안 운영 77~79](https://ains-lab.github.io/floci-cloud-lab/labs/#governance)

77편은 Floci에서 태그 드리프트 복구를 실행합니다. 78편의 설계 심사와 79편의 보안 점검·보고는 같은 사진 서비스를 대상으로 한 오프라인 모의 실습입니다. 실제 클라우드 계정이나 고객 자료는 필요하지 않습니다.

## 문서 형식

[Ains Docs](https://ains-lab.xonacore.com/ains-docs/)의 공개 `css/site.css`, `css/portal.css`를 `static/css/`에 보관해 같은 서체·색·레이아웃을 사용합니다. 페이지를 열 때 원본 서버에 접속하지 않습니다. 포털의 문서 목록과 검색 대상은 이 저장소의 콘텐츠로 한정합니다.

## 문서 갱신과 게시

1. `content/`의 Markdown을 수정합니다. 최상위 문서와 섹션만 상단 메뉴에 표시합니다. 새 실습은 `content/labs/`에 Markdown 파일을 추가하고 `title`, `description`, `weight`(실습 순서)를 지정하세요. Hugo를 빌드하면 **실습** 목록에 자동으로 나타납니다. 홈과 실습 목록은 `content/labs/_index.md`의 `tracks`를 공유합니다. 새 과정은 시작 번호(`first`) 오름차순으로 추가합니다. 다음 과정이 시작되기 전까지 같은 과정으로 분류합니다. 기존 `id`와 실습별 `url`은 공유된 주소이므로 유지하고, 새 실습에 기존 `url`을 복사하지 않습니다. 구축 단계·상태·검증 기준은 `data/stages.json`에서 한 번만 수정합니다.
2. [Hugo 0.152.2](https://github.com/gohugoio/hugo/releases/tag/v0.152.2) 일반판으로 `hugo server`를 실행해 표시된 로컬 URL에서 미리 봅니다.
3. 저장소 루트에서 다음 명령을 실행합니다. `docs/`는 생성물 전용입니다.

   ```sh
   hugo --cleanDestinationDir
   python3 -m unittest discover -s tests -v
   ```

4. 소스와 갱신된 `docs/`를 같은 커밋으로 `main`에 반영합니다. GitHub Pages가 `main:/docs`를 게시합니다. 생성된 HTML은 직접 편집하지 않습니다.

실습 절차서는 복사용 명령과 실행 기록을 나눕니다. 실행 기록은 **명령 직전 시각(KST) → 실제 명령 → 실제 출력** 순서로 적습니다. 최초 실행에 시각이 없으면 그대로 밝히고, 나중에 다시 실행한 결과에는 ‘재확인’이라고 표시합니다.

공개 기록에는 실습 데이터만 사용합니다. 실제 AWS 키, kubeconfig, 내부 주소, 운영 데이터는 올리지 않습니다.