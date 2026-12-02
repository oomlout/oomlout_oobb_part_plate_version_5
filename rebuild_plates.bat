@echo off
setlocal
pushd "%~dp0" || exit /b 1

echo Rebuilding the full plate catalogue with 7 mm corners...
python -u action_make_all.py
set "build_result=%ERRORLEVEL%"

popd
if "%build_result%"=="0" (
    echo Plate catalogue rebuild complete.
) else (
    echo Plate catalogue rebuild failed with exit code %build_result%. See the error above.
)
pause
exit /b %build_result%
