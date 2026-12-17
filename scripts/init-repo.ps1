$ErrorActionPreference = "Stop"

function Invoke-Checked {
    param(
        [Parameter(Mandatory = $true)]
        [scriptblock]$Command
    )
    & $Command
    if ($LASTEXITCODE -ne 0) {
        exit $LASTEXITCODE
    }
}

Write-Host "[1/4] Git 저장소 초기화 (main 브랜치)..."
Invoke-Checked { git init -b main }

Write-Host "[2/4] 의존성 설치..."
Invoke-Checked { npm ci }

Write-Host "[3/4] 린트·테스트·빌드 검증..."
Invoke-Checked { npm run lint }
Invoke-Checked { npm test }
Invoke-Checked { npm run build }

Write-Host "[4/4] 첫 커밋 생성..."
Invoke-Checked { git add . }
Invoke-Checked { git commit -m "chore: initialize open-humanity-hub" }

Write-Host "완료! 이제 아래 명령으로 GitHub 원격 저장소에 푸시하세요:"
Write-Host "  git remote add origin <GitHub 저장소 URL>"
Write-Host "  git push -u origin main"
