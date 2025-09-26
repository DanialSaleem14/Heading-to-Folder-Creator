#!/usr/bin/env python3
"""
Comprehensive Testing Script for Document Sorter
Tests the system with various document types and scenarios
"""

import os
import shutil
import time
import pandas as pd
from datetime import datetime
import subprocess
import sys

def run_document_sorter():
    """Run the document sorter and capture results"""
    print("🔄 Running document sorter...")
    
    try:
        # Run the document sorter
        result = subprocess.run([sys.executable, "document_sorter.py"], 
                              capture_output=True, text=True, encoding='utf-8')
        
        if result.returncode == 0:
            print("✅ Document sorter completed successfully")
            return True, result.stdout
        else:
            print(f"❌ Document sorter failed: {result.stderr}")
            return False, result.stderr
            
    except Exception as e:
        print(f"❌ Error running document sorter: {e}")
        return False, str(e)

def analyze_results():
    """Analyze the sorting results"""
    print("\n📊 Analyzing results...")
    
    results = {}
    
    # Check if results file exists
    if os.path.exists("Sortierergebnisse.xlsx"):
        try:
            df = pd.read_excel("Sortierergebnisse.xlsx")
            results['total_documents'] = len(df)
            results['categories_used'] = df['Vorläufige Kategorie'].nunique()
            results['avg_confidence'] = df['Sicherheits-Score'].mean()
            results['low_confidence'] = len(df[df['Sicherheits-Score'] < 0.5])
            
            print(f"   📄 Total documents processed: {results['total_documents']}")
            print(f"   📁 Categories used: {results['categories_used']}")
            print(f"   📈 Average confidence: {results['avg_confidence']:.3f}")
            print(f"   ⚠️ Low confidence classifications: {results['low_confidence']}")
            
        except Exception as e:
            print(f"❌ Error reading results file: {e}")
            results['error'] = str(e)
    else:
        print("❌ No results file found")
        results['error'] = "No results file"
    
    # Check folder structure
    if os.path.exists("sortiert"):
        folders = [f for f in os.listdir("sortiert") if os.path.isdir(os.path.join("sortiert", f))]
        results['folders_created'] = len(folders)
        results['folders'] = folders
        
        # Count documents in each folder
        folder_counts = {}
        for folder in folders:
            folder_path = os.path.join("sortiert", folder)
            files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]
            folder_counts[folder] = len(files)
        
        results['folder_counts'] = folder_counts
        print(f"   📂 Folders created: {results['folders_created']}")
        
        # Show folder distribution
        print("   📊 Document distribution:")
        for folder, count in sorted(folder_counts.items(), key=lambda x: x[1], reverse=True):
            if count > 0:
                print(f"      {folder}: {count} documents")
    
    return results

def test_specific_scenarios():
    """Test specific classification scenarios"""
    print("\n🎯 Testing specific scenarios...")
    
    scenarios = {
        "Financial Documents": ["sample_invoice.txt", "reminder.txt", "receipt.txt"],
        "Legal Documents": ["employment_contract.txt", "rental_contract.txt", "court_summons.txt"],
        "Health Documents": ["medical_report.txt", "prescription.txt"],
        "Travel Documents": ["hotel_booking.txt", "flight_ticket.txt"],
        "Education Documents": ["certificate.txt", "diploma.txt"],
        "Personal Documents": ["id_copy.txt"],
        "Technical Documents": ["manual.txt"],
        "Mixed Content": ["mixed_document.txt"],
        "Foreign Language": ["foreign_document.txt"]
    }
    
    results = {}
    
    for scenario, files in scenarios.items():
        print(f"\n   Testing {scenario}:")
        found_files = []
        
        for file in files:
            # Check if file was processed
            for folder in os.listdir("sortiert"):
                folder_path = os.path.join("sortiert", folder)
                if os.path.exists(os.path.join(folder_path, file)):
                    found_files.append((file, folder))
                    break
        
        if found_files:
            print(f"      ✅ Found {len(found_files)}/{len(files)} files")
            for file, folder in found_files:
                print(f"         {file} → {folder}")
        else:
            print(f"      ❌ No files found for this scenario")
        
        results[scenario] = found_files
    
    return results

def performance_test():
    """Test performance with large number of documents"""
    print("\n⚡ Performance testing...")
    
    # Count documents
    if os.path.exists("dokumente"):
        doc_count = len([f for f in os.listdir("dokumente") if f.endswith('.txt')])
        print(f"   📄 Processing {doc_count} documents...")
        
        # Measure time
        start_time = time.time()
        success, output = run_document_sorter()
        end_time = time.time()
        
        if success:
            processing_time = end_time - start_time
            docs_per_second = doc_count / processing_time if processing_time > 0 else 0
            
            print(f"   ⏱️ Processing time: {processing_time:.2f} seconds")
            print(f"   📈 Documents per second: {docs_per_second:.2f}")
            
            return {
                'doc_count': doc_count,
                'processing_time': processing_time,
                'docs_per_second': docs_per_second
            }
        else:
            print("   ❌ Performance test failed")
            return {'error': 'Processing failed'}
    else:
        print("   ❌ No dokumente folder found")
        return {'error': 'No documents folder'}

def generate_test_report():
    """Generate a comprehensive test report"""
    print("\n📋 Generating test report...")
    
    report = {
        'test_date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'system_info': {
            'python_version': sys.version,
            'platform': os.name
        }
    }
    
    # Run all tests
    print("\n" + "="*60)
    print("🧪 COMPREHENSIVE DOCUMENT SORTER TEST")
    print("="*60)
    
    # Performance test
    performance = performance_test()
    report['performance'] = performance
    
    # Analyze results
    analysis = analyze_results()
    report['analysis'] = analysis
    
    # Test scenarios
    scenarios = test_specific_scenarios()
    report['scenarios'] = scenarios
    
    # Save report
    report_file = f"test_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    
    try:
        import json
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        print(f"\n✅ Test report saved to: {report_file}")
    except Exception as e:
        print(f"❌ Error saving report: {e}")
    
    # Summary
    print("\n" + "="*60)
    print("📊 TEST SUMMARY")
    print("="*60)
    
    if 'doc_count' in performance:
        print(f"Documents processed: {performance['doc_count']}")
        print(f"Processing time: {performance['processing_time']:.2f}s")
        print(f"Performance: {performance['docs_per_second']:.2f} docs/sec")
    
    if 'total_documents' in analysis:
        print(f"Total documents: {analysis['total_documents']}")
        print(f"Categories used: {analysis['categories_used']}")
        print(f"Average confidence: {analysis['avg_confidence']:.3f}")
        print(f"Low confidence: {analysis['low_confidence']}")
    
    # Test success rate
    total_scenarios = len(scenarios)
    successful_scenarios = sum(1 for files in scenarios.values() if files)
    success_rate = (successful_scenarios / total_scenarios) * 100 if total_scenarios > 0 else 0
    
    print(f"Scenario success rate: {success_rate:.1f}% ({successful_scenarios}/{total_scenarios})")
    
    if success_rate >= 80:
        print("✅ Overall test result: EXCELLENT")
    elif success_rate >= 60:
        print("⚠️ Overall test result: GOOD")
    elif success_rate >= 40:
        print("⚠️ Overall test result: FAIR")
    else:
        print("❌ Overall test result: NEEDS IMPROVEMENT")
    
    return report

def cleanup_for_testing():
    """Clean up previous test results"""
    print("🧹 Cleaning up for fresh test...")
    
    # Remove previous results
    if os.path.exists("Sortierergebnisse.xlsx"):
        os.remove("Sortierergebnisse.xlsx")
        print("   🗑️ Removed previous results file")
    
    # Clean sortiert folder
    if os.path.exists("sortiert"):
        shutil.rmtree("sortiert")
        print("   🗑️ Cleaned sortiert folder")
    
    # Remove test reports
    for file in os.listdir("."):
        if file.startswith("test_report_") and file.endswith(".json"):
            os.remove(file)
            print(f"   🗑️ Removed {file}")

def main():
    """Main testing function"""
    print("🧪 Comprehensive Document Sorter Test Suite")
    print("=" * 60)
    
    while True:
        print("\nTest Options:")
        print("1. Run full comprehensive test")
        print("2. Run performance test only")
        print("3. Run scenario test only")
        print("4. Analyze existing results")
        print("5. Clean up for fresh test")
        print("6. Exit")
        
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == "1":
            print("\n🚀 Starting comprehensive test...")
            cleanup_for_testing()
            report = generate_test_report()
            
        elif choice == "2":
            print("\n⚡ Running performance test...")
            performance = performance_test()
            
        elif choice == "3":
            print("\n🎯 Running scenario test...")
            scenarios = test_specific_scenarios()
            
        elif choice == "4":
            print("\n📊 Analyzing existing results...")
            analysis = analyze_results()
            
        elif choice == "5":
            cleanup_for_testing()
            
        elif choice == "6":
            print("👋 Goodbye!")
            break
            
        else:
            print("❌ Invalid choice. Please enter 1-6.")

if __name__ == "__main__":
    main()
