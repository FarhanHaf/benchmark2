param(
    [Parameter(Mandatory=$true)]
    [ValidateSet("frankenphp", "roadrunner")]
    [string]$Server,

    [Parameter(Mandatory=$true)]
    [string]$Scenario,

    [Parameter(Mandatory=$true)]
    [int]$Run
)

$ErrorActionPreference = "Stop"

$prefix = "${Server}_${Scenario}_run${Run}"

Write-Host "=== Test: $Server - $Scenario - Run $Run ===" -ForegroundColor Green

$targetUrl = switch ($Server) {
    "frankenphp"  { "http://benchmark-frankenphp" }
    "roadrunner"  { "http://benchmark-roadrunner:8080" }
}

$port = switch ($Server) {
    "frankenphp"  { "8001" }
    "roadrunner"  { "8002" }
}

# Reset container
Write-Host "Resetting container..." -ForegroundColor Yellow
docker-compose restart $Server
Start-Sleep -Seconds 20

# Health check
Write-Host "Health check..." -ForegroundColor Yellow
$healthUrl = "http://localhost:${port}/health"
try {
    $health = Invoke-RestMethod -Uri $healthUrl -TimeoutSec 10
    Write-Host "  Status: OK" -ForegroundColor Green
} catch {
    Write-Error "Health check failed for $Server at $healthUrl : $_"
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
