Set-Location -Path "$PSScriptRoot\backend"
Write-Host "Menyalakan Server AgriVision Padi (cuda2050) di http://127.0.0.1:8000 ..." -ForegroundColor Green
& "C:\Users\VICTUS\AppData\Local\Programs\Python\Python311\python.exe" -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
