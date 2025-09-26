@echo off
echo Document Sorter - Running the AI Document Organizer
echo ==================================================

echo Checking if Python is available...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed or not in PATH.
    echo Please run install_and_run.bat first to set up the environment.
    pause
    exit /b 1
)

echo.
echo Starting document sorting process...
echo This may take a few minutes depending on the number of documents.
echo.

python document_sorter.py

echo.
echo Process completed! Check the 'sortiert' folder for organized documents.
echo Results are saved in 'Sortierergebnisse.xlsx'
echo.
pause
