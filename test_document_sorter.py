#!/usr/bin/env python3
"""
Test script for Document Sorter
This script tests basic functionality without requiring actual documents
"""

import os
import tempfile
import shutil
from document_sorter import (
    KNOWN_LABELS, THRESHOLD, UNSICHER_ORDNER,
    ensure_dir, extract_keywords, create_folder_structure
)

def test_folder_creation():
    """Test folder structure creation"""
    print("Testing folder creation...")
    
    # Create temporary directory for testing
    test_dir = tempfile.mkdtemp()
    original_target_dir = "sortiert"
    
    try:
        # Test ensure_dir function
        test_path = os.path.join(test_dir, "test_folder")
        ensure_dir(test_path)
        
        assert os.path.exists(test_path), "Folder was not created"
        print("✅ Folder creation test passed")
        
        return True
    except Exception as e:
        print(f"❌ Folder creation test failed: {e}")
        return False
    finally:
        # Cleanup
        shutil.rmtree(test_dir, ignore_errors=True)

def test_keyword_extraction():
    """Test keyword extraction functionality"""
    print("Testing keyword extraction...")
    
    try:
        # Test German text
        german_text = "Rechnung für Strom und Gas. Betrag: 150 Euro. Fälligkeitsdatum: 15. Januar."
        keywords = extract_keywords(german_text)
        
        assert keywords is not None, "Keywords should not be None"
        assert isinstance(keywords, str), "Keywords should be a string"
        print(f"✅ Keyword extraction test passed: '{keywords}'")
        
        # Test empty text
        empty_keywords = extract_keywords("")
        assert empty_keywords == "Sonstiges", "Empty text should return 'Sonstiges'"
        print("✅ Empty text keyword extraction test passed")
        
        return True
    except Exception as e:
        print(f"❌ Keyword extraction test failed: {e}")
        return False

def test_constants():
    """Test that all constants are properly defined"""
    print("Testing constants...")
    
    try:
        assert isinstance(KNOWN_LABELS, list), "KNOWN_LABELS should be a list"
        assert len(KNOWN_LABELS) > 0, "KNOWN_LABELS should not be empty"
        assert isinstance(THRESHOLD, (int, float)), "THRESHOLD should be a number"
        assert 0 <= THRESHOLD <= 1, "THRESHOLD should be between 0 and 1"
        assert isinstance(UNSICHER_ORDNER, str), "UNSICHER_ORDNER should be a string"
        
        print(f"✅ Constants test passed:")
        print(f"   - {len(KNOWN_LABELS)} categories defined")
        print(f"   - Threshold: {THRESHOLD}")
        print(f"   - Uncertain folder: '{UNSICHER_ORDNER}'")
        
        return True
    except Exception as e:
        print(f"❌ Constants test failed: {e}")
        return False

def test_imports():
    """Test that all required imports work"""
    print("Testing imports...")
    
    try:
        # Test core imports
        import pandas as pd
        import re
        from collections import Counter
        
        # Test optional imports (these might fail on some systems)
        try:
            from sentence_transformers import SentenceTransformer
            print("✅ SentenceTransformers import successful")
        except ImportError:
            print("⚠️ SentenceTransformers not available (will be installed by setup.py)")
        
        try:
            from transformers import pipeline
            print("✅ Transformers import successful")
        except ImportError:
            print("⚠️ Transformers not available (will be installed by setup.py)")
        
        print("✅ Basic imports test passed")
        return True
        
    except Exception as e:
        print(f"❌ Imports test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Running Document Sorter Tests")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_constants,
        test_folder_creation,
        test_keyword_extraction
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("✅ All tests passed! The Document Sorter is ready to use.")
        print("\n🚀 Next steps:")
        print("1. Run 'python setup.py' to install dependencies")
        print("2. Add documents to the 'dokumente' folder")
        print("3. Run 'python document_sorter.py' to sort your documents")
    else:
        print("❌ Some tests failed. Please check the error messages above.")
    
    return passed == total

if __name__ == "__main__":
    main()
