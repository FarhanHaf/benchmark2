$servers   = @("frankenphp", "roadrunner")
$scenarios = @("steady-100", "steady-500", "steady-1000", "burst")

$totalTests  = $servers.Count * $scenarios.Count * 10
$currentTest = 0

foreach ($scenario in $scenarios) {
    for ($run = 1; $run -le 10; $run++) {
        foreach ($server in $servers) {
            $currentTest++

            Write-Host ""
            Write-Host ("=" * 60) -ForegroundColor Magenta
            Write-Host "Progress : $currentTest / $totalTests" -ForegroundColor Yellow
            Write-Host "Server   : $server | Scenario: $scenario | Run: $run" -ForegroundColor Cyan
            Write-Host ("=" * 60) -ForegroundColor Magenta
            Write-Host ""

            & "$PSScriptRoot\run-test.ps1" -Server $server -Scenario $scenario -Run $run

            if ($currentTest -lt $totalTests) {
                Write-Host "`nCool-down 30 seconds..." -ForegroundColor Yellow
                Start-Sleep -Seconds 30
            }
        }
    }
}

Write-Host ""
Write-Host ("=" * 60) -ForegroundColor Green
Write-Host "ALL TESTS COMPLETE!" -ForegroundColor Green
Write-Host "Total tests executed: $totalTests" -ForegroundColor Cyan
Write-Host ("=" * 60) -ForegroundColor Green
