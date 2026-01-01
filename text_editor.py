#!/usr/bin/env python3
"""
Text Editor for Python OS
Simple text editor with basic editing capabilities
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, font
from pathlib import Path


class TextEditor:
    """Text Editor application"""
    
    def __init__(self, parent, filepath=None):
        self.window = tk.Toplevel(parent)
        self.window.title("Text Editor - Untitled")
        self.window.geometry("800x600")
        
        self.current_file = None
        self.modified = False
        
        # Create UI
        self.create_ui()
        
        # Load file if provided
        if filepath:
            self.open_file(filepath)
            
        # Track modifications
        self.text_area.bind('<<Modified>>', self.on_modified)
        
    def create_ui(self):
        """Create the text editor UI"""
        # Menu bar
        menubar = tk.Menu(self.window)
        self.window.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New", command=self.new_file, accelerator="Ctrl+N")
        file_menu.add_command(label="Open", command=self.open_file_dialog, accelerator="Ctrl+O")
        file_menu.add_command(label="Save", command=self.save_file, accelerator="Ctrl+S")
        file_menu.add_command(label="Save As", command=self.save_file_as, accelerator="Ctrl+Shift+S")
        file_menu.add_separator()
        file_menu.add_command(label="Close", command=self.close_window)
        
        # Edit menu
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Undo", command=self.undo, accelerator="Ctrl+Z")
        edit_menu.add_command(label="Redo", command=self.redo, accelerator="Ctrl+Y")
        edit_menu.add_separator()
        edit_menu.add_command(label="Cut", command=self.cut, accelerator="Ctrl+X")
        edit_menu.add_command(label="Copy", command=self.copy, accelerator="Ctrl+C")
        edit_menu.add_command(label="Paste", command=self.paste, accelerator="Ctrl+V")
        edit_menu.add_separator()
        edit_menu.add_command(label="Select All", command=self.select_all, accelerator="Ctrl+A")
        
        # View menu
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_command(label="Increase Font", command=self.increase_font)
        view_menu.add_command(label="Decrease Font", command=self.decrease_font)
        
        # Toolbar
        toolbar = tk.Frame(self.window, bg="#e0e0e0", height=35)
        toolbar.pack(side=tk.TOP, fill=tk.X)
        toolbar.pack_propagate(False)
        
        tk.Button(toolbar, text="New", command=self.new_file).pack(side=tk.LEFT, padx=2, pady=2)
        tk.Button(toolbar, text="Open", command=self.open_file_dialog).pack(side=tk.LEFT, padx=2, pady=2)
        tk.Button(toolbar, text="Save", command=self.save_file).pack(side=tk.LEFT, padx=2, pady=2)
        
        # Status bar
        self.status_bar = tk.Label(self.window, text="Ready", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Text area with scrollbars
        text_frame = tk.Frame(self.window)
        text_frame.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbars
        y_scrollbar = tk.Scrollbar(text_frame)
        y_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        x_scrollbar = tk.Scrollbar(text_frame, orient=tk.HORIZONTAL)
        x_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Text widget
        self.text_area = tk.Text(
            text_frame,
            undo=True,
            font=("Courier", 11),
            wrap=tk.NONE,
            yscrollcommand=y_scrollbar.set,
            xscrollcommand=x_scrollbar.set
        )
        self.text_area.pack(fill=tk.BOTH, expand=True)
        
        y_scrollbar.config(command=self.text_area.yview)
        x_scrollbar.config(command=self.text_area.xview)
        
        # Keyboard shortcuts
        self.window.bind('<Control-n>', lambda e: self.new_file())
        self.window.bind('<Control-o>', lambda e: self.open_file_dialog())
        self.window.bind('<Control-s>', lambda e: self.save_file())
        self.window.bind('<Control-S>', lambda e: self.save_file_as())
        
        # Line numbers update
        self.text_area.bind('<KeyRelease>', self.update_status)
        self.text_area.bind('<ButtonRelease>', self.update_status)
        
        self.window.protocol("WM_DELETE_WINDOW", self.close_window)
        
    def on_modified(self, event=None):
        """Handle text modification"""
        if self.text_area.edit_modified():
            self.modified = True
            self.update_title()
            self.text_area.edit_modified(False)
            
    def update_title(self):
        """Update window title"""
        filename = self.current_file.name if self.current_file else "Untitled"
        modified_marker = " *" if self.modified else ""
        self.window.title(f"Text Editor - {filename}{modified_marker}")
        
    def update_status(self, event=None):
        """Update status bar with cursor position"""
        row, col = self.text_area.index(tk.INSERT).split('.')
        self.status_bar.config(text=f"Line: {row} | Column: {col}")
        
    def new_file(self):
        """Create a new file"""
        if self.modified:
            if not self.ask_save_changes():
                return
                
        self.text_area.delete(1.0, tk.END)
        self.current_file = None
        self.modified = False
        self.update_title()
        
    def open_file_dialog(self):
        """Open file dialog"""
        if self.modified:
            if not self.ask_save_changes():
                return
                
        filepath = filedialog.askopenfilename(
            title="Open File",
            filetypes=[("Text Files", "*.txt"), ("Python Files", "*.py"), ("All Files", "*.*")]
        )
        
        if filepath:
            self.open_file(filepath)
            
    def open_file(self, filepath):
        """Open a file"""
        try:
            with open(filepath, 'r') as f:
                content = f.read()
                
            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(1.0, content)
            self.current_file = Path(filepath)
            self.modified = False
            self.update_title()
            self.status_bar.config(text=f"Opened: {filepath}")
        except Exception as e:
            messagebox.showerror("Error", f"Cannot open file: {str(e)}")
            
    def save_file(self):
        """Save the current file"""
        if self.current_file:
            self.write_file(self.current_file)
        else:
            self.save_file_as()
            
    def save_file_as(self):
        """Save file with a new name"""
        filepath = filedialog.asksaveasfilename(
            title="Save As",
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("Python Files", "*.py"), ("All Files", "*.*")]
        )
        
        if filepath:
            self.write_file(Path(filepath))
            
    def write_file(self, filepath):
        """Write content to file"""
        try:
            content = self.text_area.get(1.0, tk.END)
            with open(filepath, 'w') as f:
                f.write(content)
                
            self.current_file = filepath
            self.modified = False
            self.update_title()
            self.status_bar.config(text=f"Saved: {filepath}")
        except Exception as e:
            messagebox.showerror("Error", f"Cannot save file: {str(e)}")
            
    def ask_save_changes(self):
        """Ask user to save changes"""
        response = messagebox.askyesnocancel(
            "Save Changes",
            "Do you want to save changes to the current file?"
        )
        
        if response:  # Yes
            self.save_file()
            return True
        elif response is None:  # Cancel
            return False
        else:  # No
            return True
            
    def close_window(self):
        """Close the window"""
        if self.modified:
            if not self.ask_save_changes():
                return
                
        self.window.destroy()
        
    def undo(self):
        """Undo last action"""
        try:
            self.text_area.edit_undo()
        except tk.TclError:
            pass
            
    def redo(self):
        """Redo last action"""
        try:
            self.text_area.edit_redo()
        except tk.TclError:
            pass
            
    def cut(self):
        """Cut selected text"""
        self.text_area.event_generate("<<Cut>>")
        
    def copy(self):
        """Copy selected text"""
        self.text_area.event_generate("<<Copy>>")
        
    def paste(self):
        """Paste text"""
        self.text_area.event_generate("<<Paste>>")
        
    def select_all(self):
        """Select all text"""
        self.text_area.tag_add(tk.SEL, "1.0", tk.END)
        self.text_area.mark_set(tk.INSERT, "1.0")
        self.text_area.see(tk.INSERT)
        
    def increase_font(self):
        """Increase font size"""
        current_font = font.Font(font=self.text_area['font'])
        size = current_font.actual()['size']
        self.text_area.config(font=("Courier", size + 1))
        
    def decrease_font(self):
        """Decrease font size"""
        current_font = font.Font(font=self.text_area['font'])
        size = current_font.actual()['size']
        if size > 6:
            self.text_area.config(font=("Courier", size - 1))
