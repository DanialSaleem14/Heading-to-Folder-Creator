@echo off
echo ========================================
echo Document Sorter - Client Setup
echo ========================================
echo.

REM Create necessary directories
echo Creating directories...
if not exist "dokumente" mkdir "dokumente"
if not exist "sortiert" mkdir "sortiert"

echo.
echo ========================================
echo SETUP COMPLETED!
echo ========================================
echo.
echo Instructions:
echo 1. Place your documents in the 'dokumente' folder
echo 2. Double-click 'Run Document Sorter.bat' to start
echo 3. Check the 'sortiert' folder for organized documents
echo.
echo Note: Make sure Tesseract OCR is installed for image processing
echo Download from: https://github.com/UB-Mannheim/tesseract/wiki
echo.
pause

