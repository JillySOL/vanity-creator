# Solana Vanity Address Generator - PowerShell Launcher
Write-Host "Starting Solana Vanity Address Generator..." -ForegroundColor Green
Write-Host ""

# Try to find Python
$pythonCmd = $null

# Check if python is in PATH
try {
    $null = Get-Command python -ErrorAction Stop
    $pythonCmd = "python"
    Write-Host "Found Python: python" -ForegroundColor Green
} catch {
    # Check if python3 is in PATH
    try {
        $null = Get-Command python3 -ErrorAction Stop
        $pythonCmd = "python3"
        Write-Host "Found Python: python3" -ForegroundColor Green
    } catch {
        # Check if py launcher is available
        try {
            $null = Get-Command py -ErrorAction Stop
            $pythonCmd = "py"
            Write-Host "Found Python: py" -ForegroundColor Green
        } catch {
            # Check common Python installation paths
            $pythonPaths = @(
                "C:\Python*\python.exe",
                "C:\Users\$env:USERNAME\AppData\Local\Programs\Python\Python*\python.exe",
                "C:\Program Files\Python*\python.exe",
                "C:\Program Files (x86)\Python*\python.exe"
            )
            
            foreach ($path in $pythonPaths) {
                $found = Get-ChildItem -Path $path -ErrorAction SilentlyContinue | Select-Object -First 1
                if ($found) {
                    $pythonCmd = "`"$($found.FullName)`""
                    Write-Host "Found Python: $($found.FullName)" -ForegroundColor Green
                    break
                }
            }
            
            if (-not $pythonCmd) {
                Write-Host "Python was not found in common locations." -ForegroundColor Red
                Write-Host ""
                Write-Host "Please try one of these solutions:" -ForegroundColor Yellow
                Write-Host "1. Install Python from https://www.python.org/downloads/" -ForegroundColor White
                Write-Host "2. Make sure Python is added to PATH during installation" -ForegroundColor White
                Write-Host "3. Use the Microsoft Store version" -ForegroundColor White
                Write-Host "4. Run manually: python vanity_generator.py" -ForegroundColor White
                Write-Host ""
                Write-Host "If Python is installed but not found, try running:" -ForegroundColor Yellow
                Write-Host "  python vanity_generator.py" -ForegroundColor White
                Write-Host "  or" -ForegroundColor White
                Write-Host "  python3 vanity_generator.py" -ForegroundColor White
                Write-Host "  or" -ForegroundColor White
                Write-Host "  py vanity_generator.py" -ForegroundColor White
                Write-Host ""
                Read-Host "Press Enter to continue"
                exit 1
            }
        }
    }
}

Write-Host ""
Write-Host "Running: $pythonCmd vanity_generator.py" -ForegroundColor Cyan
Write-Host ""

# Run the Python script
& Invoke-Expression "$pythonCmd vanity_generator.py"

Write-Host ""
Read-Host "Press Enter to continue"
