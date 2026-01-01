#!/usr/bin/env python3
"""
Python OS - A simple operating system-like environment built with Python and tkinter
Main entry point for the Python OS Desktop environment
"""

import tkinter as tk
from tkinter import ttk, messagebox
import datetime
import subprocess
import sys
from pathlib import Path

# Import OS components
from desktop import Desktop


class PythonOS:
    """Main OS class that initializes and runs the desktop environment"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Python OS")
        self.root.geometry("1024x768")
        
        # Set up the desktop
        self.desktop = Desktop(self.root)
        
        # Handle window close
        self.root.protocol("WM_DELETE_WINDOW", self.shutdown)
        
    def run(self):
        """Start the OS"""
        self.root.mainloop()
    
    def shutdown(self):
        """Shutdown the OS"""
        if messagebox.askokcancel("Shutdown", "Are you sure you want to shutdown Python OS?"):
            self.root.destroy()


def main():
    """Main entry point"""
    os = PythonOS()
    os.run()


if __name__ == "__main__":
    main()
