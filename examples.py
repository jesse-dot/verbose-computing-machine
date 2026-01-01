#!/usr/bin/env python3
"""
Example script demonstrating Python OS usage
This script shows how to use the Python OS programmatically
"""

import tkinter as tk
from desktop import Desktop
from file_manager import FileManager
from text_editor import TextEditor
from web_browser import WebBrowser
from terminal import Terminal


def demo_file_operations():
    """Demo of programmatic file operations"""
    print("Example: File Manager can be used to:")
    print("- Browse directories")
    print("- Create files and folders")
    print("- Delete, rename, and copy items")
    print("- Navigate the file system")
    

def demo_text_editing():
    """Demo of text editor capabilities"""
    print("\nExample: Text Editor features:")
    print("- Create and edit text files")
    print("- Save and load files")
    print("- Undo/Redo functionality")
    print("- Search and replace")
    print("- Keyboard shortcuts")
    

def demo_web_browsing():
    """Demo of web browser capabilities"""
    print("\nExample: Web Browser features:")
    print("- Navigate to URLs")
    print("- Built-in pages (home://, about:, help:)")
    print("- External browser integration")
    print("- History tracking")
    

def demo_terminal_commands():
    """Demo of terminal commands"""
    print("\nExample: Terminal commands available:")
    print("- ls, cd, pwd (navigation)")
    print("- mkdir, touch, rm (file operations)")
    print("- cat, echo (text operations)")
    print("- cp, mv (file management)")
    print("- whoami, date, uname (system info)")
    

def main():
    """Main demo function"""
    print("=" * 60)
    print("Python OS - Usage Examples")
    print("=" * 60)
    print()
    print("To run Python OS, execute: python3 python_os.py")
    print()
    print("Components Overview:")
    print()
    
    demo_file_operations()
    demo_text_editing()
    demo_web_browsing()
    demo_terminal_commands()
    
    print("\n" + "=" * 60)
    print("Note: Python OS requires a graphical display (X11, Wayland)")
    print("For headless environments, the modules can be imported")
    print("but the GUI applications require a display server.")
    print("=" * 60)


if __name__ == "__main__":
    main()
