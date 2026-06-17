@echo on

python "%RECIPE_DIR%\build.py"

if errorlevel 1 (
    exit /b 1
)
