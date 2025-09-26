import os
import shutil
import glob
import fitz  # PyMuPDF für PDFs
import docx
from sentence_transformers import SentenceTransformer, util
from transformers import pipeline
import pandas as pd
from collections import Counter
import re
import difflib
import matplotlib.pyplot as plt

# Für neue Formate
from odf import text, teletype
from odf.opendocument import load as load_odt
from striprtf.striprtf import rtf_to_text
import email
import extract_msg
from pptx import Presentation
from PIL import Image
import pytesseract
import xml.etree.ElementTree as ET

# ===========================
# PARAMETER
# ===========================
SOURCE_DIR = "dokumente"
TARGET_DIR = "sortiert"

# 🎯 Deine 50 Kategorien
KNOWN_LABELS = [
    # Finanzen & Verträge
    "Rechnungen", "Mahnungen", "Quittungen", "Angebote", "Bestellungen",
    "Verträge allgemein", "Arbeitsvertrag", "Mietvertrag", "Kaufvertrag",
    "Versicherung", "Steuerunterlagen", "Kontoauszüge Bank",

    # Arbeit & Schule
    "Bewerbungen", "Lebenslauf", "Zeugnisse", "Zertifikate",
    "Schulunterlagen", "Studium Uni", "Arbeitsprojekte", "Präsentationen",

    # Gesundheit & Familie
    "Arztberichte", "Rezepte", "Krankenhausunterlagen", "Impfungen",
    "Krankenkasse", "Familie", "Kinder Schule", "Haustiere",

    # Reisen & Freizeit
    "Tickets", "Hotelbuchungen", "Urlaubsplanung", "Ausweis Reisepass",
    "Führerschein", "Auto Fahrzeugpapiere", "Fahrkarten ÖPNV",
    "Events Konzertkarten",

    # Behörden & Recht
    "Personalausweis", "Steuerbescheide", "Gericht Anwalt",
    "Bußgeld Strafe", "Rente Sozialversicherung", "Meldebescheinigung",
    "Zeugenaussagen Formulare",

    # Technik & Sonstiges
    "Handbücher Bedienungsanleitungen", "Garantie Gewährleistung",
    "Software-Lizenzen", "Screenshots Notizen", "Fotos Bilder",
    "Musik Videos", "Allgemeine Dokumente Sonstiges"
]

THRESHOLD = 0.55
UNSICHER_ORDNER = "Unklar"
MERGE_SIMILARITY = 0.65
CHECK_CONTENT = False  # Optional

# ===========================
# KI-MODELLE LADEN
# ===========================
print("Loading AI models...")
embed_model = SentenceTransformer("all-MiniLM-L6-v2")
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

# ===========================
# HILFSFUNKTIONEN
# ===========================
unsupported_files = []  # für nicht unterstützte Formate

def read_txt(file):
    with open(file, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

def read_pdf(file):
    text = ""
    with fitz.open(file) as doc:
        for page in doc:
            text += page.get_text("text")
    return text

def read_docx(file):
    doc = docx.Document(file)
    return "\n".join([p.text for p in doc.paragraphs])

def read_svg(file):
    try:
        tree = ET.parse(file)
        root = tree.getroot()
        texts = []
        for elem in root.iter('{http://www.w3.org/2000/svg}text'):
            texts.append("".join(elem.itertext()))
        return " ".join(texts)
    except Exception as e:
        print(f"⚠️ Fehler beim Lesen {file}: {e}")
        return ""

def load_documents(path):
    docs = {}
    for file in glob.glob(os.path.join(path, "*")):
        ext = os.path.splitext(file)[1].lower()
        try:
            if ext == ".txt":
                docs[file] = read_txt(file)
            elif ext == ".pdf":
                docs[file] = read_pdf(file)
            elif ext == ".docx":
                docs[file] = read_docx(file)
            elif ext in [".xlsx", ".xls"]:
                df_excel = pd.read_excel(file, sheet_name=None)
                text_all = ""
                for sheet in df_excel.values():
                    text_all += " ".join(sheet.astype(str).fillna("").values.flatten())
                docs[file] = text_all
            elif ext == ".csv":
                df_csv = pd.read_csv(file)
                text_all = " ".join(df_csv.astype(str).fillna("").values.flatten())
                docs[file] = text_all
            elif ext == ".odt":
                odt_doc = load_odt(file)
                all_text = ""
                for elem in odt_doc.getElementsByType(text.P):
                    all_text += teletype.extractText(elem) + " "
                docs[file] = all_text
            elif ext == ".rtf":
                docs[file] = rtf_to_text(open(file, "r", errors="ignore").read())
            elif ext == ".eml":
                with open(file, "r", encoding="utf-8", errors="ignore") as f:
                    msg = email.message_from_file(f)
                    body = ""
                    if msg.is_multipart():
                        for part in msg.walk():
                            if part.get_content_type() == "text/plain":
                                body += part.get_payload(decode=True).decode(errors="ignore")
                    else:
                        body = msg.get_payload(decode=True).decode(errors="ignore")
                    docs[file] = (msg.get("Subject", "") or "") + " " + body
            elif ext == ".msg":
                msg = extract_msg.Message(file)
                docs[file] = (msg.subject or "") + " " + (msg.body or "")
            elif ext == ".pptx":
                prs = Presentation(file)
                text_all = ""
                for slide in prs.slides:
                    for shape in slide.shapes:
                        if hasattr(shape, "text"):
                            text_all += shape.text + " "
                docs[file] = text_all
            elif ext in [".jpg", ".jpeg", ".png", ".tiff"]:
                text_img = pytesseract.image_to_string(Image.open(file))
                docs[file] = text_img
            elif ext == ".svg":
                docs[file] = read_svg(file)
            else:
                unsupported_files.append(file)
                print(f"⚠️ Format nicht unterstützt: {file}")
        except Exception as e:
            print(f"⚠️ Fehler beim Lesen {file}: {e}")
    return docs

def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)

STOPWORDS = set("""
der die das ein eine einer einem eines und oder mit auf im am von zu für bei als ist sind war waren wird werden nicht kein keine doch noch sowie daher dann wenn nur aber
""".split())

def extract_keywords(text, topn=2):
    words = re.findall(r"\b[A-Za-zÄÖÜäöüß]{3,}\b", text.lower())
    words = [w for w in words if w not in STOPWORDS]
    most_common = [w.capitalize() for w, _ in Counter(words).most_common(topn)]
    most_common = sorted(most_common)
    return "_".join(most_common) if most_common else "Sonstiges"

def ask_merge(group_a, group_b, path_a, path_b):
    files_a = os.listdir(path_a)
    files_b = os.listdir(path_b)
    print(f"\n⚠️ Ähnliche Gruppen gefunden: '{group_a}' und '{group_b}'")
    print(f"Dateien in '{group_a}':")
    for f in files_a:
        print("  -", f)
    print(f"Dateien in '{group_b}':")
    for f in files_b:
        print("  -", f)
    answer = input("Möchten Sie diese Gruppen zusammenführen? (j/n): ").strip().lower()
    if answer == "j":
        for f in files_b:
            shutil.move(os.path.join(path_b, f), os.path.join(path_a, f))
        shutil.rmtree(path_b)
        print(f"✅ Gruppen '{group_b}' wurde in '{group_a}' zusammengeführt.\n")
        return True
    print("❌ Gruppen bleiben getrennt.\n")
    return False

# ===========================
# ORDNERSTRUKTUR ANLEGEN
# ===========================
def create_folder_structure():
    """Create the folder structure for all categories"""
    ensure_dir(TARGET_DIR)
    for label in KNOWN_LABELS + [UNSICHER_ORDNER]:
        folder_path = os.path.join(TARGET_DIR, label)
        ensure_dir(folder_path)
        print(f"Created folder: {folder_path}")

def main():
    """Main function to run the document sorting process"""
    print("Starting document sorting process...")
    
    # Check if source directory exists
    if not os.path.exists(SOURCE_DIR):
        print(f"⚠️ Source directory '{SOURCE_DIR}' does not exist. Creating it...")
        os.makedirs(SOURCE_DIR)
        print("Please add your documents to the 'dokumente' folder and run the script again.")
        return
    
    # Create folder structure
    create_folder_structure()
    
    # Load documents
    print("Loading documents...")
    documents = load_documents(SOURCE_DIR)
    
    if not documents:
        print("No documents found in the source directory.")
        return
    
    print(f"Found {len(documents)} documents to process.")
    
    # Classification
    results = []
    new_groups = {}
    
    for i, (file, text) in enumerate(documents.items(), 1):
        print(f"Processing document {i}/{len(documents)}: {os.path.basename(file)}")
        
        # Zero-shot classification
        zsc = classifier(text, KNOWN_LABELS)
        best_label = zsc["labels"][0]
        score = zsc["scores"][0]
        
        target_folder = None
        
        if score >= THRESHOLD:
            target_folder = os.path.join(TARGET_DIR, best_label)
        else:
            # Fallback to embedding similarity
            embedding = embed_model.encode(text, convert_to_tensor=True)
            label_embeddings = embed_model.encode(KNOWN_LABELS, convert_to_tensor=True)
            sims = util.cos_sim(embedding, label_embeddings)[0]
            best_idx = sims.argmax().item()
            best_sim = sims[best_idx].item()
            
            if best_sim >= THRESHOLD:
                target_folder = os.path.join(TARGET_DIR, KNOWN_LABELS[best_idx])
            else:
                # Create new category based on keywords
                keywords = extract_keywords(text, topn=2)
                if keywords not in new_groups:
                    new_groups[keywords] = os.path.join(TARGET_DIR, keywords)
                    ensure_dir(new_groups[keywords])
                target_folder = new_groups[keywords]
        
        # If still no good match, put in uncertain folder
        if score < 0.3:
            embedding = embed_model.encode(text, convert_to_tensor=True)
            label_embeddings = embed_model.encode(KNOWN_LABELS, convert_to_tensor=True)
            sims = util.cos_sim(embedding, label_embeddings)[0]
            best_sim = sims.max().item()
            
            if best_sim < 0.3:
                target_folder = os.path.join(TARGET_DIR, UNSICHER_ORDNER)
        
        # Copy file to target folder
        new_path = os.path.join(target_folder, os.path.basename(file))
        shutil.copy(file, new_path)
        
        results.append({
            "Datei": os.path.basename(file),
            "Vorläufige Kategorie": os.path.basename(target_folder),
            "Sicherheits-Score": round(score, 3)
        })
    
    # Save results
    df = pd.DataFrame(results)
    df.to_excel("Sortierergebnisse.xlsx", index=False)
    print("✅ Sortierung abgeschlossen. Ergebnisse in 'Sortierergebnisse.xlsx'.")
    
    # Print summary
    print(f"\n📊 Summary:")
    print(f"- Processed {len(documents)} documents")
    print(f"- Created {len(new_groups)} new categories based on content")
    print(f"- Results saved to 'Sortierergebnisse.xlsx'")
    
    if unsupported_files:
        print(f"- {len(unsupported_files)} files with unsupported formats were skipped")

if __name__ == "__main__":
    main()
