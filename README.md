# Document Sorter - AI-Powered Document Organization

This project automatically sorts and categorizes documents using AI-powered classification. It can handle various file formats and intelligently organizes them into predefined categories.

## Features

- **Multi-format support**: PDF, DOCX, TXT, XLSX, CSV, ODT, RTF, EML, MSG, PPTX, images (with OCR)
- **AI-powered classification**: Uses BART and sentence transformers for intelligent categorization
- **50 predefined categories**: Covering finances, work, health, travel, legal, and more
- **Automatic folder creation**: Creates folders based on document content
- **Fallback classification**: Creates new categories when documents don't fit existing ones
- **Detailed reporting**: Generates Excel reports with classification results

## Installation

### 1. Clone or Download
Download all project files to your local directory.

### 2. Run Setup
```bash
python setup.py
```

This will:
- Install all required Python packages
- Check for Tesseract OCR installation
- Create necessary directories

### 3. Install Tesseract OCR (Optional)
For image text extraction, install Tesseract OCR:

- **Windows**: Download from [GitHub](https://github.com/UB-Mannheim/tesseract/wiki)
- **macOS**: `brew install tesseract`
- **Linux**: `sudo apt-get install tesseract-ocr`

## Usage

### 1. Prepare Documents
Add your documents to the `dokumente` folder. The script supports:
- **Documents**: PDF, DOCX, TXT, ODT, RTF
- **Spreadsheets**: XLSX, XLS, CSV
- **Emails**: EML, MSG
- **Presentations**: PPTX
- **Images**: JPG, PNG, TIFF (with OCR text extraction)
- **Vector graphics**: SVG

### 2. Run the Sorter
```bash
python document_sorter.py
```

### 3. Check Results
- Organized documents will be in the `sortiert` folder
- Classification results are saved in `Sortierergebnisse.xlsx`
- New categories are automatically created based on document content

## Categories

The system includes 50 predefined categories:

### Finance & Contracts
- Rechnungen, Mahnungen, Quittungen, Angebote, Bestellungen
- Verträge allgemein, Arbeitsvertrag, Mietvertrag, Kaufvertrag
- Versicherung, Steuerunterlagen, Kontoauszüge / Bank

### Work & Education
- Bewerbungen, Lebenslauf, Zeugnisse, Zertifikate
- Schulunterlagen, Studium / Uni, Arbeitsprojekte, Präsentationen

### Health & Family
- Arztberichte, Rezepte, Krankenhausunterlagen, Impfungen
- Krankenkasse, Familie, Kinder / Schule, Haustiere

### Travel & Leisure
- Tickets, Hotelbuchungen, Urlaubsplanung, Ausweis / Reisepass
- Führerschein, Auto / Fahrzeugpapiere, Fahrkarten / ÖPNV
- Events / Konzertkarten

### Government & Legal
- Personalausweis, Steuerbescheide, Gericht / Anwalt
- Bußgeld / Strafe, Rente / Sozialversicherung, Meldebescheinigung
- Zeugenaussagen / Formulare

### Technology & Miscellaneous
- Handbücher / Bedienungsanleitungen, Garantie / Gewährleistung
- Software-Lizenzen, Screenshots / Notizen, Fotos & Bilder
- Musik & Videos, Allgemeine Dokumente / Sonstiges

## Configuration

You can modify the following parameters in `document_sorter.py`:

- `THRESHOLD = 0.55`: Confidence threshold for classification
- `MERGE_SIMILARITY = 0.65`: Similarity threshold for merging categories
- `KNOWN_LABELS`: Add or modify categories as needed

## Troubleshooting

### Common Issues

1. **Import errors**: Make sure all dependencies are installed via `setup.py`
2. **Tesseract not found**: Install Tesseract OCR for image processing
3. **Memory issues**: For large document collections, process in smaller batches
4. **Encoding errors**: The script handles various encodings automatically

### Performance Tips

- The first run downloads AI models (~500MB), subsequent runs are faster
- Processing time depends on document count and complexity
- Large PDF files may take longer to process

## Requirements

- Python 3.7+
- 4GB+ RAM recommended
- 1GB+ disk space for AI models

## License

This project is open source. Feel free to modify and distribute according to your needs.
# Heading-to-Folder-Creator
