# Contributing to Open Humanity Hub

인류 발전에 기여하는 공익·오픈소스 프로젝트 제안을 환영합니다.

## 프로젝트 추가 방법

1. 이 저장소를 Fork하고 새 브랜치를 생성합니다.
   ```bash
   git checkout -b feat/add-project-name
   ```
2. `data/initiatives.json`에 아래 형식에 맞춰 프로젝트를 추가합니다.
   - `id`: 영문 소문자·하이픈 조합의 고유 ID
   - `name`: 공식 프로젝트 명칭
   - `category`: `humanitarian-mapping`, `citizen-science`, `distributed-computing`, `open-knowledge`, `climate-health` 중 하나
   - `effort`: 예상 참여 시간 또는 방식 (예: `5 min`, `10 min`, `Background`)
   - `url`: `https://`로 시작하는 공식 사이트 주소
   - `summary`: 한국어 한 줄 설명 (11자 이상)
3. 아래 명령어가 모두 통과하는지 확인한 뒤 Pull Request를 생성합니다.
   ```bash
   npm run lint
   npm test
   npm run build
   ```

## 라이선스 동의

별도 명시가 없는 한, 본 저장소에 제출된 모든 기여는 프로젝트의 이중 라이선스(`MIT OR Apache-2.0`) 조건 하에 배포되는 것에 동의한 것으로 간주됩니다.
