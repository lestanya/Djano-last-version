
$logFile = "C:\Logs\monitor_$(Get-Date -Format 'yyyyMMdd').txt"

function Write-Log {
    param ([string]$message)
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    "[$timestamp] $message" | Out-File -FilePath $logFile -Append
}

while ($true) {
    $cmdProcesses = Get-WmiObject Win32_Process -Filter "name='cmd.exe'"


    foreach ($process in $cmdProcess)
    {
        $commandLine = $process.CommandLine  
        $parentProcessId = $process.ParentProcessId  
        $parentProcess = Get-WmiObject Win32_Process -Filter "ProcessId = $parentProcessId" | Select-Object Name, CommandLine

        Write-Log "Запущен cmd.exe:"
        Write-Log "     PID: $($process.ProcessId)"
        Write-Log "     Командная строка:  $commandLine"
        Write-Log "     Родительский процесс:  $($parentProcess.Name) (PID : $parentProcessId)"
        Write-Log "     Команда родителя:   $($parentProcess.CommandLine)"
        Write-Log "-----------------------------------------------------------------"
}

    Start-Sleep -Seconds 5
}