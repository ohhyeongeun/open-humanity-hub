# Open Humanity Hub

인류 발전에 기여하는 시민 과학, 인도주의 지도 제작, 분산 컴퓨팅, 오픈 지식, 기후·보건 프로젝트를 큐레이션하는 오픈소스 허브입니다.

## 빠른 시작

```bash
npm ci
npm run dev
```

## 검증 및 빌드

```bash
npm run lint
npm test
npm run build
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
