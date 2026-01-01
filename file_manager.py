#!/usr/bin/env python3
"""
File Manager for Python OS
Browse and manage files and directories
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import os
from pathlib import Path
import shutil


class FileManager:
    """File Manager application"""
    
    def __init__(self, parent):
        self.window = tk.Toplevel(parent)
        self.window.title("File Manager")
        self.window.geometry("800x600")
        
        # Start at home directory
        self.current_path = Path.home()
        
        # Create UI
        self.create_ui()
        self.refresh_view()
        
    def create_ui(self):
        """Create the file manager UI"""
        # Toolbar
        toolbar = tk.Frame(self.window, bg="#e0e0e0", height=40)
        toolbar.pack(side=tk.TOP, fill=tk.X)
        toolbar.pack_propagate(False)
        
        # Navigation buttons
        tk.Button(toolbar, text="⬆ Up", command=self.go_up).pack(side=tk.LEFT, padx=2, pady=5)
        tk.Button(toolbar, text="🏠 Home", command=self.go_home).pack(side=tk.LEFT, padx=2, pady=5)
        tk.Button(toolbar, text="🔄 Refresh", command=self.refresh_view).pack(side=tk.LEFT, padx=2, pady=5)
        
        # Path bar
        self.path_var = tk.StringVar()
        path_entry = tk.Entry(toolbar, textvariable=self.path_var, font=("Arial", 10))
        path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5, pady=5)
        path_entry.bind('<Return>', lambda e: self.navigate_to_path())
        
        # Action buttons
        action_frame = tk.Frame(self.window, bg="#f0f0f0")
        action_frame.pack(side=tk.BOTTOM, fill=tk.X)
        
        tk.Button(action_frame, text="New Folder", command=self.new_folder).pack(side=tk.LEFT, padx=5, pady=5)
        tk.Button(action_frame, text="New File", command=self.new_file).pack(side=tk.LEFT, padx=5, pady=5)
        tk.Button(action_frame, text="Delete", command=self.delete_item).pack(side=tk.LEFT, padx=5, pady=5)
        tk.Button(action_frame, text="Rename", command=self.rename_item).pack(side=tk.LEFT, padx=5, pady=5)
        tk.Button(action_frame, text="Copy", command=self.copy_item).pack(side=tk.LEFT, padx=5, pady=5)
        
        # File list with scrollbar
        list_frame = tk.Frame(self.window)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.file_listbox = tk.Listbox(
            list_frame,
            font=("Courier", 10),
            yscrollcommand=scrollbar.set
        )
        self.file_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.file_listbox.yview)
        
        # Double-click to open
        self.file_listbox.bind('<Double-Button-1>', lambda e: self.open_selected())
        
    def refresh_view(self):
        """Refresh the file listing"""
        self.file_listbox.delete(0, tk.END)
        self.path_var.set(str(self.current_path))
        
        try:
            items = sorted(self.current_path.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
            
            for item in items:
                if item.is_dir():
                    display = f"📁 {item.name}/"
                else:
                    size = item.stat().st_size
                    size_str = self.format_size(size)
                    display = f"📄 {item.name} ({size_str})"
                
                self.file_listbox.insert(tk.END, display)
        except PermissionError:
            messagebox.showerror("Error", "Permission denied to access this directory")
            self.go_home()
        except Exception as e:
            messagebox.showerror("Error", f"Error reading directory: {str(e)}")
            
    def format_size(self, size):
        """Format file size in human-readable format"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024.0:
                return f"{size:.1f} {unit}"
            size /= 1024.0
        return f"{size:.1f} TB"
        
    def get_selected_path(self):
        """Get the path of the selected item"""
        selection = self.file_listbox.curselection()
        if not selection:
            return None
            
        item_text = self.file_listbox.get(selection[0])
        # Remove icon and size info
        item_name = item_text.split(' ', 1)[1].split(' (')[0].rstrip('/')
        return self.current_path / item_name
        
    def open_selected(self):
        """Open the selected file or directory"""
        path = self.get_selected_path()
        if not path:
            return
            
        if path.is_dir():
            self.current_path = path
            self.refresh_view()
        else:
            # Open file in text editor
            try:
                from text_editor import TextEditor
                editor = TextEditor(self.window, str(path))
            except Exception as e:
                messagebox.showerror("Error", f"Cannot open file: {str(e)}")
                
    def go_up(self):
        """Go to parent directory"""
        if self.current_path.parent != self.current_path:
            self.current_path = self.current_path.parent
            self.refresh_view()
            
    def go_home(self):
        """Go to home directory"""
        self.current_path = Path.home()
        self.refresh_view()
        
    def navigate_to_path(self):
        """Navigate to the path in the entry"""
        path_str = self.path_var.get()
        try:
            new_path = Path(path_str).expanduser().resolve()
            if new_path.is_dir():
                self.current_path = new_path
                self.refresh_view()
            else:
                messagebox.showerror("Error", "Not a valid directory")
        except Exception as e:
            messagebox.showerror("Error", f"Invalid path: {str(e)}")
            
    def new_folder(self):
        """Create a new folder"""
        name = simpledialog.askstring("New Folder", "Enter folder name:")
        if name:
            try:
                (self.current_path / name).mkdir()
                self.refresh_view()
            except Exception as e:
                messagebox.showerror("Error", f"Cannot create folder: {str(e)}")
                
    def new_file(self):
        """Create a new file"""
        name = simpledialog.askstring("New File", "Enter file name:")
        if name:
            try:
                (self.current_path / name).touch()
                self.refresh_view()
            except Exception as e:
                messagebox.showerror("Error", f"Cannot create file: {str(e)}")
                
    def delete_item(self):
        """Delete the selected item"""
        path = self.get_selected_path()
        if not path:
            messagebox.showwarning("Warning", "No item selected")
            return
            
        if messagebox.askyesno("Confirm Delete", f"Delete {path.name}?"):
            try:
                if path.is_dir():
                    shutil.rmtree(path)
                else:
                    path.unlink()
                self.refresh_view()
            except Exception as e:
                messagebox.showerror("Error", f"Cannot delete: {str(e)}")
                
    def rename_item(self):
        """Rename the selected item"""
        path = self.get_selected_path()
        if not path:
            messagebox.showwarning("Warning", "No item selected")
            return
            
        new_name = simpledialog.askstring("Rename", f"Rename {path.name} to:", initialvalue=path.name)
        if new_name and new_name != path.name:
            try:
                path.rename(self.current_path / new_name)
                self.refresh_view()
            except Exception as e:
                messagebox.showerror("Error", f"Cannot rename: {str(e)}")
                
    def copy_item(self):
        """Copy the selected item"""
        path = self.get_selected_path()
        if not path:
            messagebox.showwarning("Warning", "No item selected")
            return
            
        new_name = simpledialog.askstring("Copy", f"Copy {path.name} to:", initialvalue=f"{path.name}_copy")
        if new_name:
            try:
                dest = self.current_path / new_name
                if path.is_dir():
                    shutil.copytree(path, dest)
                else:
                    shutil.copy2(path, dest)
                self.refresh_view()
            except Exception as e:
                messagebox.showerror("Error", f"Cannot copy: {str(e)}")
