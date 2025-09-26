@echo off
echo Document Sorter - Comprehensive Testing Suite
echo =============================================

echo.
echo Choose testing option:
echo 1. Generate test documents
echo 2. Run comprehensive test
echo 3. Run performance test only
echo 4. Clean up test files
echo 5. Exit
echo.

set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" (
    echo.
    echo Generating test documents...
    py test_documents_generator.py
    pause
    goto :eof
)

if "%choice%"=="2" (
    echo.
    echo Running comprehensive test...
    py comprehensive_test.py
    pause
    goto :eof
)

if "%choice%"=="3" (
    echo.
    echo Running performance test...
    py -c "import comprehensive_test; comprehensive_test.performance_test()"
    pause
    goto :eof
)

if "%choice%"=="4" (
    echo.
    echo Cleaning up test files...
    py -c "import comprehensive_test; comprehensive_test.cleanup_for_testing()"
    py test_documents_generator.py
    echo 4
    pause
    goto :eof
)

if "%choice%"=="5" (
    echo Goodbye!
    goto :eof
)

echo Invalid choice. Please run the script again.
pause
