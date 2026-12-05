# Runs the load test at 5 load levels, 60 seconds each, and builds the results table.
# 1) In terminal 1:  python target.py
# 2) In terminal 2:  .\run_levels.ps1
New-Item -ItemType Directory -Force results | Out-Null

foreach ($users in 20, 60, 100, 140, 200) {
    Write-Host "=== $users users ==="
    locust -f locustfile.py --host http://127.0.0.1:8000 `
        --headless --users $users --spawn-rate 20 --run-time 60s `
        --reset-stats --csv "results/users_$users" --only-summary
}

python summarize.py
