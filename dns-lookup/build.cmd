@echo off
setlocal
set "project=%~dp0"
set "compiler=%WINDIR%\Microsoft.NET\Framework\v4.0.30319\csc.exe"
"%compiler%" /nologo /target:winexe /platform:anycpu /optimize+ /codepage:65001 ^
  "/out:%project%DomainLookup.exe" "/win32manifest:%project%app.manifest" ^
  /reference:System.Windows.Forms.dll /reference:System.Drawing.dll /reference:System.Runtime.Serialization.dll ^
  "%project%MainWindow.cs" "%project%HistoryWindow.cs" "%project%HistoryStore.cs" "%project%DnsLookup.cs"
exit /b %errorlevel%
