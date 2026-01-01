#!/usr/bin/env python3
"""
Desktop environment for Python OS
Manages the desktop, taskbar, and application launching
"""

import tkinter as tk
from tkinter import ttk
import datetime
import os
from pathlib import Path


class Desktop:
    """Desktop environment with taskbar and application management"""
    
    def __init__(self, parent):
        self.parent = parent
        self.windows = []
        
        # Create main desktop frame
        self.desktop_frame = tk.Frame(parent, bg="#2e5090")
        self.desktop_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create taskbar at the bottom
        self.create_taskbar()
        
        # Create desktop icons
        self.create_desktop_icons()
        
        # Update clock
        self.update_clock()
        
    def create_taskbar(self):
        """Create the taskbar at the bottom of the screen"""
        self.taskbar = tk.Frame(self.desktop_frame, bg="#1e3050", height=40)
        self.taskbar.pack(side=tk.BOTTOM, fill=tk.X)
        self.taskbar.pack_propagate(False)
        
        # Start menu button
        self.start_btn = tk.Button(
            self.taskbar,
            text="⚙ Start",
            bg="#3e6090",
            fg="white",
            font=("Arial", 10, "bold"),
            relief=tk.RAISED,
            command=self.show_start_menu
        )
        self.start_btn.pack(side=tk.LEFT, padx=5, pady=5)
        
        # Application buttons frame
        self.app_buttons_frame = tk.Frame(self.taskbar, bg="#1e3050")
        self.app_buttons_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        # Clock
        self.clock_label = tk.Label(
            self.taskbar,
            text="",
            bg="#1e3050",
            fg="white",
            font=("Arial", 10)
        )
        self.clock_label.pack(side=tk.RIGHT, padx=10)
        
    def create_desktop_icons(self):
        """Create icons on the desktop"""
        icon_frame = tk.Frame(self.desktop_frame, bg="#2e5090")
        icon_frame.pack(side=tk.LEFT, anchor=tk.NW, padx=10, pady=10)
        
        # File Manager icon
        self.create_icon(icon_frame, "📁\nFile Manager", self.open_file_manager)
        
        # Text Editor icon
        self.create_icon(icon_frame, "📝\nText Editor", self.open_text_editor)
        
        # Web Browser icon
        self.create_icon(icon_frame, "🌐\nWeb Browser", self.open_web_browser)
        
        # Terminal icon
        self.create_icon(icon_frame, "⌨\nTerminal", self.open_terminal)
        
    def create_icon(self, parent, text, command):
        """Create a desktop icon"""
        btn = tk.Button(
            parent,
            text=text,
            bg="#4e7090",
            fg="white",
            font=("Arial", 10),
            width=12,
            height=4,
            relief=tk.RAISED,
            command=command
        )
        btn.pack(pady=5)
        
    def update_clock(self):
        """Update the taskbar clock"""
        now = datetime.datetime.now()
        time_str = now.strftime("%I:%M %p\n%m/%d/%Y")
        self.clock_label.config(text=time_str)
        self.parent.after(1000, self.update_clock)
        
    def show_start_menu(self):
        """Show the start menu"""
        menu = tk.Menu(self.parent, tearoff=0)
        menu.add_command(label="File Manager", command=self.open_file_manager)
        menu.add_command(label="Text Editor", command=self.open_text_editor)
        menu.add_command(label="Web Browser", command=self.open_web_browser)
        menu.add_command(label="Terminal", command=self.open_terminal)
        menu.add_separator()
        menu.add_command(label="About", command=self.show_about)
        menu.add_command(label="Shutdown", command=self.parent.quit)
        
        # Show menu at button position
        x = self.start_btn.winfo_rootx()
        y = self.start_btn.winfo_rooty()
        menu.post(x, y - 200)
        
    def open_file_manager(self):
        """Open the file manager application"""
        from file_manager import FileManager
        FileManager(self.desktop_frame)
        
    def open_text_editor(self):
        """Open the text editor application"""
        from text_editor import TextEditor
        TextEditor(self.desktop_frame)
        
    def open_web_browser(self):
        """Open the web browser application"""
        from web_browser import WebBrowser
        WebBrowser(self.desktop_frame)
        
    def open_terminal(self):
        """Open the terminal application"""
        from terminal import Terminal
        Terminal(self.desktop_frame)
        
    def show_about(self):
        """Show about dialog"""
        about_text = """Python OS v1.0
        
A simple operating system-like environment
built with Python and tkinter.

Features:
• Desktop Environment
• File Manager
• Text Editor
• Web Browser
• Terminal

Created with Python 3"""
        
        tk.messagebox.showinfo("About Python OS", about_text)
