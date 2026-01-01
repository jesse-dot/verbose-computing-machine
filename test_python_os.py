#!/usr/bin/env python3
"""
Test script for Python OS - validates basic functionality
"""

import sys
import os
import tkinter as tk

# Test imports
def test_imports():
    """Test that all modules can be imported"""
    print("Testing module imports...")
    
    try:
        import desktop
        print("✓ desktop module imported")
    except Exception as e:
        print(f"✗ desktop module failed: {e}")
        return False
        
    try:
        import file_manager
        print("✓ file_manager module imported")
    except Exception as e:
        print(f"✗ file_manager module failed: {e}")
        return False
        
    try:
        import text_editor
        print("✓ text_editor module imported")
    except Exception as e:
        print(f"✗ text_editor module failed: {e}")
        return False
        
    try:
        import web_browser
        print("✓ web_browser module imported")
    except Exception as e:
        print(f"✗ web_browser module failed: {e}")
        return False
        
    try:
        import terminal
        print("✓ terminal module imported")
    except Exception as e:
        print(f"✗ terminal module failed: {e}")
        return False
        
    return True

def test_tkinter():
    """Test tkinter availability"""
    print("\nTesting tkinter...")
    try:
        root = tk.Tk()
        root.withdraw()
        print("✓ tkinter is available and working")
        root.destroy()
        return True
    except Exception as e:
        print(f"✗ tkinter test failed: {e}")
        return False

def test_desktop_creation():
    """Test desktop environment creation"""
    print("\nTesting desktop creation...")
    try:
        root = tk.Tk()
        root.withdraw()
        from desktop import Desktop
        desktop = Desktop(root)
        print("✓ Desktop environment created successfully")
        root.destroy()
        return True
    except Exception as e:
        print(f"✗ Desktop creation failed: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 60)
    print("Python OS - Test Suite")
    print("=" * 60)
    
    results = []
    
    results.append(("Module Imports", test_imports()))
    results.append(("Tkinter", test_tkinter()))
    results.append(("Desktop Creation", test_desktop_creation()))
    
    print("\n" + "=" * 60)
    print("Test Results Summary")
    print("=" * 60)
    
    for test_name, result in results:
        status = "PASSED" if result else "FAILED"
        symbol = "✓" if result else "✗"
        print(f"{symbol} {test_name}: {status}")
    
    all_passed = all(result for _, result in results)
    
    print("=" * 60)
    if all_passed:
        print("All tests PASSED! ✓")
        return 0
    else:
        print("Some tests FAILED! ✗")
        return 1

if __name__ == "__main__":
    sys.exit(main())
