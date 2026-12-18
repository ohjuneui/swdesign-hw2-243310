# 좌석 예약 서비스 릴리스 자동화 및 무중단 배포

- 학번: 243310
- 이름: 오준의

## 1. 프로젝트 소개

Flask 기반 좌석 예약 서비스를 개발하고 GitHub Actions,
Docker, GHCR, Nginx를 이용하여 릴리스 자동화,
블루그린 배포, 롤백 및 기능 깃발을 구현하였다.

## 2. 릴리스 자동화

버전 태그를 GitHub에 push하면 자동으로 테스트를 실행하고,
테스트가 성공한 경우에만 Docker 이미지를 GHCR에 등록한다.

```bash
git tag v0.1.0
git push origin v0.1.0
```

- v0.1.0: 기본 좌석 목록 제공
- v0.2.0: 층 정보 기능 추가
- v0.3.0-fail: 테스트 실패로 릴리스 차단

## 3. 컨테이너 실행

```bash
sudo docker network create seatnet

sudo docker run -d --name blue --network seatnet -p 5001:5000 ghcr.io/ohjuneui/swdesign-hw2-243310:v0.1.0

sudo docker run -d --name green --network seatnet -p 5002:5000 ghcr.io/ohjuneui/swdesign-hw2-243310:v0.2.0

sudo docker run -d --name proxy --network seatnet -p 8080:80 -v "$PWD/deploy:/etc/nginx/conf.d:ro" nginx:alpine
```

## 4. 블루그린 배포

```bash
bash switch.sh blue
bash switch.sh green
curl http://localhost:8080/health
```

switch.sh는 대상 컨테이너의 상태를 확인하고,
정상일 경우에만 Nginx 설정을 변경한다.

## 5. 실패 응답 측정

```bash
bash monitor.sh
```

0.1초의 요청 사이 대기 시간을 적용하여 총 300회 요청을 측정하였다.

| 배포 방식 | 전체 요청 | 성공 | 실패 |
|---|---:|---:|---:|
| 블루그린 | 300 | 300 | 0 |
| 동일 포트 교체 | 300 | 298 | 2 |

## 6. 롤백

```bash
bash switch.sh blue
curl http://localhost:8080/health
```

v0.2.0에서 v0.1.0으로 복구하였다.
측정된 롤백 소요 시간은 418ms이다.

## 7. 기능 깃발

FEATURE_FLOOR 환경변수로 층 정보 기능을 제어한다.

- FEATURE_FLOOR=true: 층 정보 출력
- FEATURE_FLOOR=false: 기존 좌석 번호만 출력

동일한 v0.2.0 이미지에서 환경변수를 변경하여
이미지 재빌드 없이 기능을 활성화하거나 비활성화하였다.

## 8. 실습 환경

- WSL Ubuntu
- Python / Flask
- Docker
- GitHub Actions
- GitHub Container Registry
- Nginx
