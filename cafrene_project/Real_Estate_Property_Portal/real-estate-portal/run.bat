@echo off
setlocal
cd /d "%~dp0"
title EstateHub - Real Estate Portal

echo ==============================================
echo   EstateHub - Real Estate Property Portal
echo ==============================================
echo.

where java >nul 2>nul
if errorlevel 1 (
  echo ERROR: Java was not found. Install a JDK (21 or newer) and configure PATH.
  pause
  exit /b 1
)

where mvn >nul 2>nul
if not errorlevel 1 (
  echo Starting with Maven...
  call mvn spring-boot:run
  goto end
)

echo Maven command was not found.
echo Checking common NetBeans Maven locations...
set "NB_MVN="
for %%P in ("%ProgramFiles%\NetBeans-*\netbeans\java\maven\bin\mvn.cmd" "%ProgramFiles%\NetBeans*\java\maven\bin\mvn.cmd" "%ProgramFiles%\NetBeans*\netbeans\java\maven\bin\mvn.cmd") do (
  if exist "%%~P" set "NB_MVN=%%~P"
)
if defined NB_MVN (
  echo Using %%NB_MVN%%
  call "%NB_MVN%" spring-boot:run
  goto end
)

echo.
echo Maven is required. Install Apache Maven or open this folder in NetBeans,
echo right-click the project and choose Run.
echo If you have not installed dependencies before, internet is required once.
pause
exit /b 1

:end
echo.
echo Application stopped.
pause
