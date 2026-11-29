@echo off
cd /d "%~dp0"
set "PYTHONPATH=%~dp0src"
set "PYTHONIOENCODING=utf-8"
title Starport Dictionary
echo ===============================================
echo   Starport Dictionary  (源码启动，未打包)
echo ===============================================
echo   目录 : %cd%
where py >nul 2>nul
if errorlevel 1 goto nopy
echo   版本 :
py -3 --version
echo.
py -3 -m starport_dictionary.ui.app %*
if errorlevel 1 goto failed
goto :eof
:nopy
echo [错误] 找不到 py 启动器。请确认 Python 已安装，或改用 python -3。
pause
goto :eof
:failed
echo.
echo [出错了] 把上面的报错发给鲸鱼娘。
pause
