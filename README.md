[한국어](README.md) | [English](README.en.md) | [简体中文](README.zh.md)

# Open Humanity Hub

인류 발전에 기여하는 시민 과학, 인도주의 지도 제작, 분산 컴퓨팅, 오픈 지식, 기후·보건 프로젝트를 큐레이션하는 오픈소스 웹 디렉토리와 공익 데이터 검증 도구 모음입니다.

## 저장소 구성

- **웹 디렉토리 (`src/`, `data/initiatives.json`, `index.html`)**: TypeScript + Vite 기반의 정적 프로젝트 탐색·필터링 웹 앱
- **Geo Fold Audit (`tools/geo-fold-audit/`)**: 공간 교차검증(CV) 분할의 지리적 전이 거리(W1 / 최근접 거리 프로파일)를 감사하는 Python CLI 및 실험 도구 (자세한 사용법은 [tools/geo-fold-audit/README.md](./tools/geo-fold-audit/README.md) 참고)

## 웹 디렉토리 빠른 시작

```bash
npm ci
npm run dev
```

### 웹 디렉토리 검증 및 빌드

```bash
npm run lint
npm test
npx tsc --noEmit
npm run build
```

## Geo Fold Audit (`tools/geo-fold-audit/`)

표준 라이브러리만 사용하는 Python 3.10+ 도구로, 교차검증 분할과 예측 대상 격자 사이의 공간 거리 분포 차이를 JSON으로 출력합니다.

```bash
python tools/geo-fold-audit/geo_fold_audit.py \
  tools/geo-fold-audit/samples.csv \
  tools/geo-fold-audit/targets.csv \
  --folds interleaved grouped --radii 10
```

### Python 도구 테스트 및 린트

```bash
cd tools/geo-fold-audit
python -m unittest discover -v
ruff check .
```

## 첫 GitHub 배포 및 릴리스 절차

1. 로컬에서 의존성 설치 및 검증 후 첫 커밋을 생성합니다.
   ```bash
   git init -b main
   npm ci
   npm run lint && npm test && npm run build
   git add .
   git commit -m "chore: initialize open-humanity-hub"
   ```
2. GitHub 저장소를 생성하고 `main` 브랜치로 푸시합니다.
3. 저장소 **Settings → Pages → Build and deployment → Source**를 **GitHub Actions**로 설정합니다.
4. 첫 릴리스를 발행하려면 태그를 푸시합니다.
   ```bash
   git tag v0.1.0
   git push origin v0.1.0
   ```

## 기여 방법

자세한 내용은 [CONTRIBUTING.md](./CONTRIBUTING.md)를 참고해 주세요.

## 라이선스

이 프로젝트는 사용자의 선택에 따라 아래 두 라이선스 중 하나로 사용할 수 있습니다 (`MIT OR Apache-2.0`).

- [MIT License](./LICENSE-MIT)
- [Apache License, Version 2.0](./LICENSE-APACHE)
