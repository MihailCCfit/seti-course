$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
$bin='C:\Program Files\Wireshark'
$dev=& "$bin\dumpcap.exe" -D | Where-Object {$_ -match 'NPF_Loopback'}
if(!$dev){throw 'Npcap loopback is unavailable'}
$idx=($dev -split '\.')[0]
$file=Join-Path $PSScriptRoot ("ICMP-"+(Get-Date -Format yyyyMMdd-HHmmss)+".pcapng")
if(Test-Path $file){throw 'Capture already exists'}
$cap=Start-Process "$bin\dumpcap.exe" -WindowStyle Hidden -PassThru -ArgumentList "-i $idx -p -f ""icmp and host 127.0.0.1"" -a duration:6 -w ""$file"""
Start-Sleep 2
ping.exe -n 2 127.0.0.1
$cap.WaitForExit()
$types=@(& "$bin\tshark.exe" -r $file -T fields -e icmp.type)
if(($types -join ',') -ne '8,0,8,0'){throw 'Unexpected ICMP exchange'}
Write-Output $file
