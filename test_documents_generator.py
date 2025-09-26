#!/usr/bin/env python3
"""
Test Documents Generator
Creates various types of test documents to thoroughly test the document sorting system
"""

import os
import random
from datetime import datetime, timedelta
import json

def create_test_documents():
    """Generate a comprehensive set of test documents"""
    
    # Ensure dokumente directory exists
    os.makedirs("dokumente", exist_ok=True)
    
    # Document templates with various content types
    documents = {
        # FINANCIAL DOCUMENTS
        "invoice_1.txt": """
RECHNUNG

Rechnungsnummer: R-2024-001
Datum: 15. September 2024

Rechnungssteller:
Tech Solutions GmbH
Musterstraße 123
12345 Berlin

Rechnungsempfänger:
Max Mustermann
Beispielweg 456
67890 München

Leistungen:
- Software-Entwicklung: 40 Stunden à 80€ = 3.200€
- Beratung: 8 Stunden à 100€ = 800€

Zwischensumme: 4.000€
Mehrwertsteuer (19%): 760€
Gesamtbetrag: 4.760€

Zahlungsziel: 14 Tage
Zahlungsart: Überweisung
        """,
        
        "invoice_2.txt": """
INVOICE

Invoice No: INV-2024-089
Date: March 22, 2024

From:
Digital Agency Ltd.
Tech Street 45
10001 New York

To:
ABC Company
Business Ave 123
20001 Berlin

Services:
- Web Development: 60 hours @ $120 = $7,200
- Design: 20 hours @ $100 = $2,000

Subtotal: $9,200
Tax (10%): $920
Total: $10,120

Payment Terms: 30 days
        """,
        
        "reminder.txt": """
MAHNUNG

Mahnnummer: M-2024-005
Datum: 10. Oktober 2024

Sehr geehrter Herr Mustermann,

wir möchten Sie daran erinnern, dass die Rechnung R-2024-001
über 4.760€ noch nicht beglichen wurde.

Fälligkeitsdatum: 29. September 2024
Zahlungsziel überschritten um: 11 Tage

Bitte überweisen Sie den Betrag bis zum 20. Oktober 2024.

Bei Nichtzahlung behalten wir uns rechtliche Schritte vor.

Mit freundlichen Grüßen
Tech Solutions GmbH
        """,
        
        "receipt.txt": """
QUITTUNG

Quittungsnummer: Q-2024-156
Datum: 5. November 2024

Erhalten von: Anna Schmidt
Betrag: 250,00 Euro
Zweck: Beratungsleistungen IT-Sicherheit

Zahlungsart: Barzahlung

Vielen Dank für Ihr Vertrauen!

Tech Consulting GmbH
Berater: Dr. Michael Weber
        """,
        
        # CONTRACT DOCUMENTS
        "employment_contract.txt": """
ARBEITSVERTRAG

Zwischen der Firma Tech Solutions GmbH (Arbeitgeber) und Max Mustermann (Arbeitnehmer) wird folgender Arbeitsvertrag geschlossen:

§1 Arbeitsplatz
Der Arbeitnehmer wird als Senior Software-Entwickler beschäftigt.

§2 Arbeitszeit
Die regelmäßige Arbeitszeit beträgt 40 Stunden pro Woche.

§3 Vergütung
Das monatliche Bruttogehalt beträgt 5.000€.

§4 Probezeit
Die Probezeit beträgt 6 Monate.

§5 Kündigungsfristen
Die Kündigungsfrist beträgt 4 Wochen zum Monatsende.

§6 Urlaub
Der Arbeitnehmer hat Anspruch auf 30 Tage bezahlten Urlaub pro Jahr.

Ort, Datum: Berlin, 01. Oktober 2024
        """,
        
        "rental_contract.txt": """
MIETVERTRAG

Vermieter: Immobilien AG
Mietobjekt: Wohnung, Musterstraße 123, 12345 Berlin

Mieter: Lisa Müller
Geburtsdatum: 15.03.1985

Miete: 1.200€ monatlich
Nebenkosten: 150€ monatlich
Kaution: 2.400€

Mietbeginn: 01. Januar 2024
Mietende: 31. Dezember 2024

Besondere Vereinbarungen:
- Haustiere nicht erlaubt
- Rauchen auf dem Balkon erlaubt

Unterschriften:
Vermieter: _________________
Mieter: _________________
        """,
        
        # HEALTH DOCUMENTS
        "medical_report.txt": """
ARZTBERICHT

Patient: Maria Schmidt
Geburtsdatum: 22.07.1978
Versicherungsnummer: A123456789

Untersuchungsdatum: 18. Oktober 2024
Arzt: Dr. med. Thomas Weber
Fachrichtung: Allgemeinmedizin

Diagnose:
Akute Bronchitis mit leichter Atemnot

Behandlung:
- Antibiotika: Amoxicillin 500mg, 3x täglich
- Hustenmittel: Codein-haltiges Präparat
- Bettruhe empfohlen

Kontrolle: In einer Woche

Dr. med. Thomas Weber
Praxis für Allgemeinmedizin
        """,
        
        "prescription.txt": """
REZEPT

Patient: Peter Müller
Geburtsdatum: 10.05.1965

Medikament: Ibuprofen 400mg
Packungsgröße: 50 Stück
Dosierung: 3x täglich 1 Tablette
Dauer: 7 Tage

Arzt: Dr. med. Sarah Klein
Datum: 20. Oktober 2024

Apotheke: Stadt-Apotheke
Adresse: Hauptstraße 45, 12345 Berlin
        """,
        
        # TRAVEL DOCUMENTS
        "hotel_booking.txt": """
HOTELBUCHUNG

Buchungsnummer: HB-2024-789
Datum: 12. Oktober 2024

Hotel: Grand Hotel Berlin
Adresse: Unter den Linden 77, 10117 Berlin

Gast: Familie Weber
Check-in: 25. November 2024, 15:00
Check-out: 28. November 2024, 11:00

Zimmer: Doppelzimmer Superior
Preis pro Nacht: 180€
Anzahl Nächte: 3
Gesamtpreis: 540€

Inklusive: Frühstück, WLAN, Fitness-Center

Zahlung: Kreditkarte (Mastercard)
        """,
        
        "flight_ticket.txt": """
FLUGTICKET

Buchungsnummer: LH-789456
Passagier: Michael Schmidt

Flug: LH 441
Von: Frankfurt (FRA)
Nach: München (MUC)
Datum: 15. November 2024
Abflug: 14:30
Ankunft: 15:45

Sitzplatz: 12A
Klasse: Economy
Preis: 89€

Check-in: Online bis 2 Stunden vor Abflug
        """,
        
        # LEGAL DOCUMENTS
        "court_summons.txt": """
VORLADUNG ZUR GERICHTSVERHANDLUNG

Aktenzeichen: 123 C 456/24
Gericht: Amtsgericht Berlin

Geladen: Max Mustermann
Anschrift: Musterstraße 123, 12345 Berlin

Verhandlungstermin: 15. Dezember 2024, 09:00 Uhr
Sitzungssaal: Raum 201

Streitwert: 2.500€
Verfahren: Zivilrechtliche Forderung

Wichtiger Hinweis:
Das Nichterscheinen kann zur Entscheidung ohne mündliche Verhandlung führen.

Amtsgericht Berlin
        """,
        
        # EDUCATION DOCUMENTS
        "certificate.txt": """
ZERTIFIKAT

Herr Max Mustermann hat erfolgreich den Kurs
"Python für Data Science" abgeschlossen.

Kursdauer: 40 Stunden
Datum: 15. Oktober 2024

Leistung: Sehr gut (95 Punkte)

Aussteller: Tech Academy Berlin
Dozent: Prof. Dr. Sarah Weber

Zertifikatsnummer: ZA-2024-789
        """,
        
        "diploma.txt": """
ABSCHLUSSZEUGNIS

Max Mustermann
geboren am 15. März 1990

hat das Studium der Informatik
an der Technischen Universität Berlin
mit dem akademischen Grad
Bachelor of Science (B.Sc.)

mit der Gesamtnote 1,8 (sehr gut)
abgeschlossen.

Berlin, 15. Juli 2018

Der Rektor
Prof. Dr. Thomas Schmidt
        """,
        
        # PERSONAL DOCUMENTS
        "id_copy.txt": """
PERSONALAUSWEIS KOPIE

Name: Anna Weber
Vorname: Maria
Geburtsdatum: 22.08.1985
Geburtsort: München
Staatsangehörigkeit: Deutsch

Ausweisnummer: T22000129
Ausstellungsdatum: 15.06.2020
Ausstellende Behörde: Stadt München

Anschrift: Hauptstraße 45, 80331 München
        """,
        
        # TECHNICAL DOCUMENTS
        "manual.txt": """
BEDIENUNGSANLEITUNG

Produkt: Smart Home Controller SHC-200
Hersteller: TechHome Solutions

Inhalt:
1. Sicherheitshinweise
2. Installation
3. Erste Inbetriebnahme
4. Konfiguration
5. Wartung
6. Fehlerbehebung

Wichtige Sicherheitshinweise:
- Nur von Fachpersonal installieren
- Netzstecker vor Wartungsarbeiten ziehen
- Nicht in feuchten Räumen verwenden

Support: support@techhome.de
Telefon: 0800-TECHHOME
        """,
        
        # MIXED CONTENT (should be challenging)
        "mixed_document.txt": """
DOKUMENT

Datum: 20. Oktober 2024

Betreff: Verschiedene Angelegenheiten

1. Rechnung über 500€ für Software-Lizenz
2. Termin beim Arzt am 25.10.2024
3. Flugticket nach Paris gebucht
4. Arbeitsvertrag unterschrieben
5. Hotelreservierung für Urlaub

Anhänge: Verschiedene Belege

Kontakt: max@email.com
        """,
        
        # FOREIGN LANGUAGE (should go to uncertain)
        "foreign_document.txt": """
DOCUMENTO

Fecha: 20 de octubre de 2024

Estimado cliente,

Le informamos que su pedido número PED-2024-123
ha sido procesado y será enviado en los próximos días.

Productos:
- Software de gestión: 2 licencias
- Consultoría: 10 horas

Total: €1,500

Gracias por su confianza.

Atentamente,
Tech Solutions España
        """
    }
    
    # Create all test documents
    created_files = []
    for filename, content in documents.items():
        filepath = os.path.join("dokumente", filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content.strip())
        created_files.append(filename)
        print(f"✅ Created: {filename}")
    
    return created_files

def create_random_documents(count=10):
    """Create additional random documents for stress testing"""
    
    # Random content templates
    templates = [
        "Rechnung für {service} über {amount}€",
        "Vertrag zwischen {party1} und {party2}",
        "Arztbesuch am {date} - Diagnose: {diagnosis}",
        "Buchung: {type} für {destination}",
        "Zeugnis für {student} - Note: {grade}",
        "Versicherungsschutz für {item}",
        "Steuerbescheid für das Jahr {year}",
        "Mahnung über {amount}€",
        "Garantie für {product}",
        "Zertifikat: {course} erfolgreich abgeschlossen"
    ]
    
    # Random values
    services = ["Beratung", "Software", "Design", "Marketing", "Support"]
    amounts = ["150", "300", "750", "1200", "2500"]
    parties = ["Firma A", "Firma B", "Privatperson", "Behörde"]
    dates = ["15.10.2024", "22.11.2024", "05.12.2024"]
    destinations = ["Berlin", "München", "Hamburg", "Paris", "London"]
    students = ["Max Mustermann", "Anna Schmidt", "Peter Weber"]
    grades = ["1,0", "1,3", "2,0", "2,3"]
    diagnoses = ["Erkältung", "Rückenschmerzen", "Kopfschmerzen"]
    types = ["Hotel", "Flug", "Zug", "Bus"]
    years = ["2023", "2024"]
    items = ["Auto", "Haus", "Haftpflicht", "Krankenversicherung"]
    products = ["Laptop", "Smartphone", "Kamera", "Fernseher"]
    courses = ["Python", "JavaScript", "Design", "Marketing"]
    
    created_files = []
    for i in range(count):
        template = random.choice(templates)
        
        # Fill template with random values
        content = template.format(
            service=random.choice(services),
            amount=random.choice(amounts),
            party1=random.choice(parties),
            party2=random.choice(parties),
            date=random.choice(dates),
            diagnosis=random.choice(diagnoses),
            type=random.choice(types),
            destination=random.choice(destinations),
            student=random.choice(students),
            grade=random.choice(grades),
            year=random.choice(years),
            item=random.choice(items),
            product=random.choice(products),
            course=random.choice(courses)
        )
        
        filename = f"random_doc_{i+1:03d}.txt"
        filepath = os.path.join("dokumente", filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        created_files.append(filename)
        print(f"✅ Created random: {filename}")
    
    return created_files

def cleanup_test_documents():
    """Remove all test documents"""
    dokumente_dir = "dokumente"
    if os.path.exists(dokumente_dir):
        files = os.listdir(dokumente_dir)
        for file in files:
            if file.endswith('.txt'):
                os.remove(os.path.join(dokumente_dir, file))
                print(f"🗑️ Removed: {file}")
        print("✅ All test documents cleaned up")

def main():
    """Main function to manage test documents"""
    print("🧪 Test Documents Generator")
    print("=" * 50)
    
    while True:
        print("\nOptions:")
        print("1. Create comprehensive test documents")
        print("2. Create random test documents")
        print("3. Create both comprehensive and random")
        print("4. Clean up all test documents")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            print("\nCreating comprehensive test documents...")
            files = create_test_documents()
            print(f"\n✅ Created {len(files)} comprehensive test documents")
            
        elif choice == "2":
            count = input("How many random documents? (default 10): ").strip()
            count = int(count) if count.isdigit() else 10
            print(f"\nCreating {count} random test documents...")
            files = create_random_documents(count)
            print(f"\n✅ Created {count} random test documents")
            
        elif choice == "3":
            print("\nCreating comprehensive test documents...")
            comprehensive = create_test_documents()
            
            count = input("How many random documents? (default 10): ").strip()
            count = int(count) if count.isdigit() else 10
            print(f"\nCreating {count} random test documents...")
            random_docs = create_random_documents(count)
            
            total = len(comprehensive) + len(random_docs)
            print(f"\n✅ Created {total} test documents total")
            
        elif choice == "4":
            confirm = input("Are you sure you want to delete all test documents? (y/n): ").strip().lower()
            if confirm == 'y':
                cleanup_test_documents()
            else:
                print("❌ Cleanup cancelled")
                
        elif choice == "5":
            print("👋 Goodbye!")
            break
            
        else:
            print("❌ Invalid choice. Please enter 1-5.")

if __name__ == "__main__":
    main()
