param(
    [Parameter(Mandatory=$true)]
    [ValidateSet(2, 4, 8)]
    [int]$Workers,

    [Parameter(Mandatory=$false)]
    [switch]$Restart
)

$ErrorActionPreference = "Stop"

$projectRoot = Resolve-Path "$PSScriptRoot\.."
$caddyfilePath = Join-Path $projectRoot "frankenphp\Caddyfile"
$rrYamlPath = Join-Path $projectRoot "roadrunner\.rr.yaml"

Write-Host "====================================================" -ForegroundColor Cyan
Write-Host "  Mengonfigurasi Worker Count: $Workers Workers" -ForegroundColor Cyan
Write-Host "====================================================" -ForegroundColor Cyan

# 1. Update FrankenPHP Caddyfile
# Rasio konsisten 2:1 (2x worker count) sesuai standar metodologi dan rekomendasi resmi
$numThreads = $Workers * 2

$caddyContent = @"
{
    frankenphp {
        num_threads $numThreads
    }
}

:80 {
    root * /app/public
    php_server {
        worker /app/public/index.php $Workers
    }
}
"@

Set-Content -Path $caddyfilePath -Value $caddyContent -Encoding utf8
Write-Host "[OK] FrankenPHP Caddyfile diperbarui:" -ForegroundColor Green
Write-Host "     - worker count : $Workers"
Write-Host "     - num_threads  : $numThreads"

# 2. Update RoadRunner .rr.yaml
$rrContent = @"
version: "3"

server:
  command: "php -d zend_extension=opcache worker.php"

http:
  address: 0.0.0.0:8080
  pool:
    num_workers: $Workers
    max_jobs: 1000
    allocate_timeout: 60s
    destroy_timeout: 60s

logs:
  mode: production
  level: error
"@

Set-Content -Path $rrYamlPath -Value $rrContent -Encoding utf8
Write-Host "[OK] RoadRunner .rr.yaml diperbarui:" -ForegroundColor Green
Write-Host "     - num_workers  : $Workers"

if ($Restart) {
    Write-Host "`nMerestart container FrankenPHP dan RoadRunner..." -ForegroundColor Yellow
    Push-Location $projectRoot
    try {
        docker-compose restart frankenphp roadrunner
        Start-Sleep -Seconds 15
        Write-Host "[OK] Container berhasil direstart dengan $Workers worker." -ForegroundColor Green
    } finally {
        Pop-Location
    }
}

Write-Host "`nKonfigurasi worker ($Workers worker) siap digunakan!`n" -ForegroundColor Green
