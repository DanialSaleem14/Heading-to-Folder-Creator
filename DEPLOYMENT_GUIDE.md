# Document Sorter - Deployment Guide

This guide explains how to create a standalone executable for your Document Sorter application that can run on any Windows PC without requiring Python installation or IDE setup.

## 📋 Prerequisites

### For Building the Executable:
- Python 3.8 or higher installed
- All dependencies from `requirements.txt`
- Windows 10/11 (for building)

### For Client PCs:
- Windows 10/11
- Tesseract OCR (for image text extraction)
- No Python installation required

## 🚀 Quick Start (For You - Building)

1. **Run the Build Script:**
   ```cmd
   build_executable.bat
   ```
   This will:
   - Install PyInstaller
   - Install all dependencies
   - Build the executable

2. **Find Your Executable:**
   The executable will be created at: `dist\DocumentSorter.exe`

## 📦 Creating a Client Package

1. **Copy these files to a new folder:**
   - `dist\DocumentSorter.exe`
   - `setup_client.bat`
   - `Run Document Sorter.bat`

2. **Create this folder structure:**
   ```
   DocumentSorter_Client/
   ├── DocumentSorter.exe
   ├── setup_client.bat
   ├── Run Document Sorter.bat
   ├── dokumente/          (empty folder)
   └── sortiert/           (empty folder)
   ```

3. **Zip the entire folder** for easy distribution

## 👥 Client Installation (For End Users)

### Option 1: Automatic Setup
1. Extract the zip file to desired location
2. Run `setup_client.bat` as administrator
3. Double-click `Run Document Sorter.bat` to start

### Option 2: Manual Setup
1. Extract the zip file
2. Create folders named `dokumente` and `sortiert`
3. Place documents in `dokumente` folder
4. Run `DocumentSorter.exe`

## 🔧 Required: Tesseract OCR Installation

**Important:** Clients need Tesseract OCR for image processing:

### Windows Installation:
1. Download from: https://github.com/UB-Mannheim/tesseract/wiki
2. Install with default settings
3. Add to PATH (usually automatic)

### Alternative - Include in Package:
You can also include Tesseract OCR in your client package by:
1. Downloading the portable version
2. Including it in the `DocumentSorter_Client` folder
3. Modifying the executable to use the local Tesseract

## 📁 Supported File Formats

The application supports:
- **Text:** .txt, .rtf
- **Documents:** .pdf, .docx, .odt
- **Spreadsheets:** .xlsx, .xls, .csv
- **Presentations:** .pptx
- **Email:** .eml, .msg
- **Images:** .jpg, .jpeg, .png, .tiff (with OCR)
- **Vector:** .svg

## 🎯 How It Works for Clients

1. **Place Documents:** Add files to `dokumente` folder
2. **Run Application:** Double-click `Run Document Sorter.bat`
3. **AI Processing:** Application analyzes and categorizes documents
4. **Results:** Find organized files in `sortiert` folder
5. **Summary:** Check `Sortierergebnisse.xlsx` for details

## 📊 Document Categories

The AI automatically sorts documents into 50+ categories including:
- **Finance:** Invoices, Contracts, Bank Statements
- **Work:** Applications, Certificates, Work Projects  
- **Health:** Medical Reports, Prescriptions, Insurance
- **Travel:** Tickets, Bookings, ID Documents
- **Legal:** Tax Documents, Court Papers, Forms
- **Technology:** Manuals, Software Licenses, Screenshots

## 🛠️ Troubleshooting

### Common Issues:

**"DocumentSorter.exe not found"**
- Make sure all files are in the same folder
- Check file permissions

**"No documents found"**
- Add files to the `dokumente` folder
- Check file formats are supported

**"Tesseract not found"**
- Install Tesseract OCR
- Restart the application

**Slow processing:**
- Normal for large files
- First run downloads AI models (internet required)

### Performance Tips:
- Process documents in batches of 50-100
- Ensure stable internet connection for AI models
- Close other applications for better performance

## 📝 File Sizes

- **Executable:** ~200-500 MB (includes AI models)
- **Client Package:** ~300-600 MB (with Tesseract)
- **Processing Speed:** ~1-5 seconds per document

## 🔒 Security Notes

- All processing happens locally on client PC
- No data sent to external servers
- Documents remain on client's computer
- AI models downloaded once, cached locally

## 📞 Support

For issues or questions:
1. Check this guide first
2. Verify Tesseract OCR installation
3. Check Windows compatibility
4. Ensure sufficient disk space (1GB+ recommended)

---

**Ready to deploy?** Run `build_executable.bat` and follow the steps above!


