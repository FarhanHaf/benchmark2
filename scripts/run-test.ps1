param(
    [Parameter(Mandatory=$true)]
    [ValidateSet("frankenphp", "roadrunner")]
    [string]$Server,

    [Parameter(Mandatory=$true)]
    [string]$Scenario,

    [Parameter(Mandatory=$true)]
    [int]$Run,

    [Parameter(Mandatory=$false)]
    [ValidateSet(2, 4, 8)]
    [int]$Workers = 4
)

$ErrorActionPreference = "Stop"

# Pastikan konfigurasi worker aktif sesuai parameter
& "$PSScriptRoot\configure-workers.ps1" -Workers $Workers

$prefix = "${Server}_${Scenario}_w${Workers}_run${Run}"

Write-Host "=== Test: $Server | Scenario: $Scenario | Workers: $Workers | Run: $Run ===" -ForegroundColor Green

$targetUrl = switch ($Server) {
    "frankenphp"  { "http://benchmark-frankenphp" }
    "roadrunner"  { "http://benchmark-roadrunner:8080" }
}

$port = switch ($Server) {
    "frankenphp"  { "8001" }
    "roadrunner"  { "8002" }
}

# Pastikan container berjalan dan fresh
Write-Host "Ensuring container $Server is running and fresh..." -ForegroundColor Yellow
docker-compose up -d $Server
docker-compose restart $Server
Start-Sleep -Seconds 10

# Health check dengan mekanisme retry
Write-Host "Health check..." -ForegroundColor Yellow
$healthUrl = "http://localhost:${port}/health"
$maxRetries = 6
$retryCount = 0
$healthOk = $false

while (-not $healthOk -and $retryCount -lt $maxRetries) {
    $retryCount++
    try {
        $health = Invoke-RestMethod -Uri $healthUrl -TimeoutSec 5
        if ($health.status -eq "ok") {
            $healthOk = $true
            Write-Host "  Status: OK (attempt $retryCount)" -ForegroundColor Green
        }
    } catch {
        if ($retryCount -lt $maxRetries) {
            Write-Host "  Menunggu $Server siap (percobaan $retryCount/$maxRetries)..." -ForegroundColor DarkGray
            Start-Sleep -Seconds 3
        }
    }
}

if (-not $healthOk) {
    Write-Error "Health check failed for $Server at $healthUrl setelah $maxRetries percobaan."
    exit 1
}

# Warmup
Write-Host "Warmup (40s)..." -ForegroundColor Yellow
docker-compose run --rm -e TARGET_URL=$targetUrl k6 run /scripts/warmup.js

Start-Sleep -Seconds 10

# Start system monitoring (background job)
Write-Host "Starting system monitoring..." -ForegroundColor Yellow
$monitorScript = {
    param($containerName, $prefix, $dataDir)
    while ($true) {
        $stats = docker stats --no-stream --format "{{.Container}},{{.CPUPerc}},{{.MemUsage}}" $containerName
        $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
        "$timestamp,$stats" | Out-File -Append "$dataDir/${prefix}_system.csv"
        Start-Sleep -Seconds 1
    }
}

$monitorJob = Start-Job -ScriptBlock $monitorScript `
    -ArgumentList "benchmark-${Server}", $prefix, (Resolve-Path ".\data").Path

# Execute k6 test
Write-Host "Executing k6 scenario: $Scenario..." -ForegroundColor Cyan
docker-compose run --rm `
    -e TARGET_URL=$targetUrl `
    k6 run --summary-export="/data/${prefix}_summary.json" --out "csv=/data/${prefix}_raw.csv" "/scripts/${Scenario}.js"

# Stop monitoring
Stop-Job $monitorJob -PassThru | Remove-Job

Write-Host "=== Test Complete: $prefix ===" -ForegroundColor Green
