@echo off
setlocal
pushd "%~dp0" || exit /b 1
where py >nul 2>nul
if errorlevel 1 goto python
py -3 -B verify.py
goto done
:python
python -B verify.py
:done
set "rc=%errorlevel%"
popd
if not "%rc%"=="0" echo Verification failed. See the messages above.
if /I not "%~1"=="--quiet" pause
exit /b %rc%
