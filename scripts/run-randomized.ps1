param(
    [Parameter(Mandatory=$false)]
    [int[]]$WorkersList = @(2, 4, 8),

    [Parameter(Mandatory=$false)]
    [string[]]$Servers = @("frankenphp", "roadrunner"),

    [Parameter(Mandatory=$false)]
    [string[]]$Scenarios = @("steady-100", "steady-500", "steady-1000", "burst"),

    [Parameter(Mandatory=$false)]
    [int]$Runs = 10,

    # Seed untuk randomisasi (default: gunakan waktu saat ini)
    # Simpan seed ini di log agar hasil bisa direproduksi bila diperlukan
    [Parameter(Mandatory=$false)]
    [int]$RandomSeed = (Get-Date).Millisecond + (Get-Date).Second * 1000
)

$ErrorActionPreference = "Stop"

# ============================================================
# GENERATE SEMUA KOMBINASI TEST
# ============================================================
# Setiap kombinasi (server, scenario, workers, run) dibuat
# sebagai objek terstruktur, lalu DIACAK urutan eksekusinya.
# Data disimpan menggunakan nama file DETERMINISTIK:
#   {server}_{scenario}_w{workers}_run{run}
# sehingga agregasi dan analisis tidak terpengaruh oleh urutan.
# ============================================================

$allTests = [System.Collections.Generic.List[PSObject]]::new()

foreach ($workers in $WorkersList) {
    foreach ($scenario in $Scenarios) {
        for ($run = 1; $run -le $Runs; $run++) {
            foreach ($server in $Servers) {
                $allTests.Add([PSCustomObject]@{
                    Server   = $server
                    Scenario = $scenario
                    Workers  = $workers
                    Run      = $run
                })
            }
        }
    }
}

# Acak urutan menggunakan Fisher-Yates dengan seed tertentu
$rng = [System.Random]::new($RandomSeed)
$shuffled = [System.Collections.Generic.List[PSObject]]::new($allTests)
for ($i = $shuffled.Count - 1; $i -gt 0; $i--) {
    $j = $rng.Next(0, $i + 1)
    $tmp = $shuffled[$i]
    $shuffled[$i] = $shuffled[$j]
    $shuffled[$j] = $tmp
}

$totalTests  = $shuffled.Count
$currentTest = 0

# ============================================================
# SIMPAN LOG URUTAN EKSEKUSI
# Berguna untuk: audit, reproduksi, dan dokumentasi skripsi
# ============================================================
$logDir     = "$PSScriptRoot\..\data\run-logs"
$timestamp  = Get-Date -Format "yyyyMMdd_HHmmss"
$logFile    = "$logDir\execution-order_$timestamp.csv"
$reportFile = "$logDir\run-report_$timestamp.txt"

New-Item -ItemType Directory -Force -Path $logDir | Out-Null

# Tulis header log urutan eksekusi
"ExecOrder,Server,Scenario,Workers,Run,FileName" | Out-File -FilePath $logFile -Encoding utf8

$execOrder = 1
foreach ($t in $shuffled) {
    $fileName = "$($t.Server)_$($t.Scenario)_w$($t.Workers)_run$($t.Run)"
    "$execOrder,$($t.Server),$($t.Scenario),$($t.Workers),$($t.Run),$fileName" | Out-File -Append -FilePath $logFile -Encoding utf8
    $execOrder++
}

# ============================================================
# TAMPILKAN RINGKASAN
# ============================================================
Write-Host "============================================================" -ForegroundColor Green
Write-Host " RANDOMIZED BENCHMARK - MULTI-WORKER SCALING" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host " Random Seed   : $RandomSeed" -ForegroundColor Yellow
Write-Host " Worker Counts : $($WorkersList -join ', ')" -ForegroundColor Cyan
Write-Host " Servers       : $($Servers -join ', ')" -ForegroundColor Cyan
Write-Host " Scenarios     : $($Scenarios -join ', ')" -ForegroundColor Cyan
Write-Host " Repetisi/Run  : $Runs" -ForegroundColor Cyan
Write-Host " Total Tests   : $totalTests" -ForegroundColor Cyan
Write-Host " Log Urutan    : $logFile" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Green
Write-Host ""
Write-Host "[INFO] Urutan pengujian DIACAK untuk menghindari order bias." -ForegroundColor DarkCyan
Write-Host "[INFO] Nama file output TETAP DETERMINISTIK: {server}_{scenario}_w{workers}_run{N}" -ForegroundColor DarkCyan
Write-Host "[INFO] Hasil agregasi & analisis tidak terpengaruh oleh urutan acak." -ForegroundColor DarkCyan
Write-Host ""

# Pastikan container berjalan
Write-Host "Menyiapkan container..." -ForegroundColor Yellow
docker-compose up -d frankenphp roadrunner
Start-Sleep -Seconds 5

# ============================================================
# CATAT METADATA LAPORAN
# ============================================================
$startTime = Get-Date
@"
========================================
RANDOMIZED BENCHMARK RUN REPORT
========================================
Start Time  : $startTime
Random Seed : $RandomSeed
Workers     : $($WorkersList -join ', ')
Servers     : $($Servers -join ', ')
Scenarios   : $($Scenarios -join ', ')
Runs        : $Runs
Total Tests : $totalTests
Log File    : $logFile
========================================
EXECUTION RESULTS:
"@ | Out-File -FilePath $reportFile -Encoding utf8

# ============================================================
# EKSEKUSI TEST DALAM URUTAN ACAK
# ============================================================
$failedTests = [System.Collections.Generic.List[string]]::new()

foreach ($test in $shuffled) {
    $currentTest++
    $pct = [math]::Round(($currentTest / $totalTests) * 100, 1)

    Write-Host ""
    Write-Host ("=" * 60) -ForegroundColor Magenta
    Write-Host " Progress  : $currentTest / $totalTests ($pct%)" -ForegroundColor Yellow
    Write-Host " Server    : $($test.Server)" -ForegroundColor Cyan
    Write-Host " Scenario  : $($test.Scenario)" -ForegroundColor Cyan
    Write-Host " Workers   : $($test.Workers)" -ForegroundColor Cyan
    Write-Host " Run       : $($test.Run)" -ForegroundColor Cyan
    Write-Host " Output    : $($test.Server)_$($test.Scenario)_w$($test.Workers)_run$($test.Run)" -ForegroundColor DarkGray
    Write-Host ("=" * 60) -ForegroundColor Magenta

    $testStart = Get-Date
    $success   = $true

    try {
        & "$PSScriptRoot\run-test.ps1" `
            -Server   $test.Server   `
            -Scenario $test.Scenario `
            -Run      $test.Run      `
            -Workers  $test.Workers
    } catch {
        $success = $false
        $errMsg  = $_.Exception.Message
        $testKey = "$($test.Server)_$($test.Scenario)_w$($test.Workers)_run$($test.Run)"
        $failedTests.Add($testKey)
        Write-Host "[ERROR] Test gagal: $testKey - $errMsg" -ForegroundColor Red
    }

    $testEnd      = Get-Date
    $testDuration = ($testEnd - $testStart).TotalSeconds

    # Tulis hasil ke report file
    $status = if ($success) { "OK" } else { "FAILED" }
    "[$currentTest/$totalTests] $status | $($test.Server) | $($test.Scenario) | w$($test.Workers) | run$($test.Run) | ${testDuration}s" |
        Out-File -Append -FilePath $reportFile -Encoding utf8

    # Cool-down antar test (kecuali test terakhir)
    if ($currentTest -lt $totalTests) {
        Write-Host "Cool-down 30 detik..." -ForegroundColor DarkGray
        Start-Sleep -Seconds 30
    }
}

# ============================================================
# RINGKASAN AKHIR
# ============================================================
$endTime      = Get-Date
$totalMinutes = [math]::Round(($endTime - $startTime).TotalMinutes, 1)

Write-Host ""
Write-Host ("=" * 60) -ForegroundColor Green
Write-Host " SEMUA PENGUJIAN SELESAI!" -ForegroundColor Green
Write-Host " Durasi Total  : $totalMinutes menit" -ForegroundColor Cyan
Write-Host " Total Dieksekusi : $totalTests" -ForegroundColor Cyan
Write-Host " Gagal        : $($failedTests.Count)" -ForegroundColor $(if ($failedTests.Count -gt 0) { "Red" } else { "Green" })
if ($failedTests.Count -gt 0) {
    Write-Host " Test yang gagal:" -ForegroundColor Red
    $failedTests | ForEach-Object { Write-Host "   - $_" -ForegroundColor Red }
}
Write-Host " Report       : $reportFile" -ForegroundColor Cyan
Write-Host ("=" * 60) -ForegroundColor Green

# Tulis penutup report
@"

========================================
SUMMARY
========================================
End Time      : $endTime
Total Duration: $totalMinutes menit
Total Tests   : $totalTests
Failed Tests  : $($failedTests.Count)
$(if ($failedTests.Count -gt 0) { "Failed List:`n" + ($failedTests -join "`n") })
========================================
"@ | Out-File -Append -FilePath $reportFile -Encoding utf8

Write-Host ""
Write-Host "Langkah berikutnya:" -ForegroundColor Yellow
Write-Host "  1. python scripts/aggregate.py" -ForegroundColor White
Write-Host "  2. python scripts/visualize.py" -ForegroundColor White
Write-Host "  3. python scripts/statistical-analysis.py" -ForegroundColor White

