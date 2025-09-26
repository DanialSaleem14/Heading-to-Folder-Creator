@echo off
title Document Sorter
echo ========================================
echo Document Sorter - AI-Powered Document Organization
echo ========================================
echo.

REM Check if executable exists
if not exist "DocumentSorter.exe" (
    echo ERROR: DocumentSorter.exe not found!
    echo Please make sure you're running this from the correct folder.
    echo.
    pause
    exit /b 1
)

REM Check if dokumente folder exists and has files
if not exist "dokumente" (
    echo Creating 'dokumente' folder...
    mkdir "dokumente"
    echo Please add your documents to the 'dokumente' folder and run this again.
    pause
    exit /b 0
)

REM Count files in dokumente folder
for /f %%i in ('dir /b "dokumente" 2^>nul ^| find /c /v ""') do set filecount=%%i

if %filecount%==0 (
    echo No documents found in 'dokumente' folder.
    echo Please add your documents to the 'dokumente' folder and run this again.
    pause
    exit /b 0
)

echo Found %filecount% document(s) to process.
echo.
echo Starting document sorting process...
echo This may take a few minutes depending on the number of documents.
echo.

REM Run the application
DocumentSorter.exe

echo.
echo ========================================
echo PROCESS COMPLETED!
echo ========================================
echo.
echo Check the 'sortiert' folder for your organized documents.
echo Results summary saved as 'Sortierergebnisse.xlsx'
echo.
pause

