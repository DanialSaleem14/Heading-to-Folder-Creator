@echo off
echo Document Sorter - Installation and Setup
echo ======================================

echo.
echo Step 1: Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed or not in PATH.
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo Python is installed!
python --version

echo.
echo Step 2: Installing required packages...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo Error installing packages. Please check the error messages above.
    pause
    exit /b 1
)

echo.
echo Step 3: Creating directories...
if not exist "dokumente" mkdir dokumente
if not exist "sortiert" mkdir sortiert

echo.
echo Step 4: Running tests...
python test_document_sorter.py

echo.
echo Setup completed! 
echo.
echo Instructions:
echo 1. Add your documents to the 'dokumente' folder
echo 2. Run: python document_sorter.py
echo 3. Check the 'sortiert' folder for organized documents
echo.
pause
