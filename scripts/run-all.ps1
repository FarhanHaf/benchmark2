param(
    # Menguji semua variasi worker dalam 1 sesi untuk konsistensi data
    [Parameter(Mandatory=$false)]
    [int[]]$WorkersList = @(2, 4, 8),

    [Parameter(Mandatory=$false)]
    [string[]]$Servers = @("frankenphp", "roadrunner"),

    [Parameter(Mandatory=$false)]
    [string[]]$Scenarios = @("steady-100", "steady-500", "steady-1000", "burst"),

    [Parameter(Mandatory=$false)]
    [int]$Runs = 10
)

$ErrorActionPreference = "Stop"

$totalTests  = $WorkersList.Count * $Servers.Count * $Scenarios.Count * $Runs
$currentTest = 0

Write-Host "============================================================" -ForegroundColor Green
Write-Host " MEMULAI AUTOMATION BENCHMARK MULTI-WORKER SCALING" -ForegroundColor Green
Write-Host " Worker Counts : $($WorkersList -join ', ')" -ForegroundColor Cyan
Write-Host " Servers       : $($Servers -join ', ')" -ForegroundColor Cyan
Write-Host " Scenarios     : $($Scenarios -join ', ')" -ForegroundColor Cyan
Write-Host " Repetisi/Run  : $Runs" -ForegroundColor Cyan
Write-Host "============================================================`n" -ForegroundColor Green

Write-Host "Menyiapkan dan memastikan container aplikasi berjalan..." -ForegroundColor Yellow
docker-compose up -d frankenphp roadrunner
Start-Sleep -Seconds 5

foreach ($workers in $WorkersList) {
    Write-Host "`n" + ("#" * 60) -ForegroundColor Magenta
    Write-Host " >>> MEMULAI BATCH PENGUJIAN: $workers WORKER <<<" -ForegroundColor Yellow
    Write-Host ("#" * 60) + "`n" -ForegroundColor Magenta

    foreach ($scenario in $Scenarios) {
        for ($run = 1; $run -le $Runs; $run++) {
            foreach ($server in $Servers) {
                $currentTest++

                Write-Host ""
                Write-Host ("=" * 60) -ForegroundColor Magenta
                Write-Host "Progress : $currentTest / $totalTests" -ForegroundColor Yellow
                Write-Host "Server   : $server | Scenario: $scenario | Workers: $workers | Run: $run" -ForegroundColor Cyan
                Write-Host ("=" * 60) -ForegroundColor Magenta
                Write-Host ""

                & "$PSScriptRoot\run-test.ps1" -Server $server -Scenario $scenario -Run $run -Workers $workers

                if ($currentTest -lt $totalTests) {
                    Write-Host "`nCool-down 30 seconds..." -ForegroundColor Yellow
                    Start-Sleep -Seconds 30
                }
            }
        }
    }
}

Write-Host ""
Write-Host ("=" * 60) -ForegroundColor Green
Write-Host "SEMUA PENGUJIAN WORKER TELAH SELESAI!" -ForegroundColor Green
Write-Host "Total pengujian dieksekusi: $totalTests" -ForegroundColor Cyan
Write-Host ("=" * 60) -ForegroundColor Green
