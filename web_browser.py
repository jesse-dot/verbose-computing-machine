#!/usr/bin/env python3
"""
Web Browser for Python OS
Simple web browser with basic navigation
"""

import tkinter as tk
from tkinter import ttk, messagebox
import webbrowser
from urllib.parse import urlparse


class WebBrowser:
    """Web Browser application"""
    
    def __init__(self, parent):
        self.window = tk.Toplevel(parent)
        self.window.title("Web Browser")
        self.window.geometry("900x700")
        
        self.history = []
        self.history_index = -1
        
        # Create UI
        self.create_ui()
        
        # Show home page
        self.show_home()
        
    def create_ui(self):
        """Create the web browser UI"""
        # Toolbar
        toolbar = tk.Frame(self.window, bg="#e0e0e0", height=40)
        toolbar.pack(side=tk.TOP, fill=tk.X)
        toolbar.pack_propagate(False)
        
        # Navigation buttons
        self.back_btn = tk.Button(toolbar, text="◄ Back", command=self.go_back, state=tk.DISABLED)
        self.back_btn.pack(side=tk.LEFT, padx=2, pady=5)
        
        self.forward_btn = tk.Button(toolbar, text="Forward ►", command=self.go_forward, state=tk.DISABLED)
        self.forward_btn.pack(side=tk.LEFT, padx=2, pady=5)
        
        tk.Button(toolbar, text="⟳ Reload", command=self.reload).pack(side=tk.LEFT, padx=2, pady=5)
        tk.Button(toolbar, text="🏠 Home", command=self.show_home).pack(side=tk.LEFT, padx=2, pady=5)
        
        # URL bar
        self.url_var = tk.StringVar()
        url_entry = tk.Entry(toolbar, textvariable=self.url_var, font=("Arial", 10))
        url_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5, pady=5)
        url_entry.bind('<Return>', lambda e: self.navigate())
        
        tk.Button(toolbar, text="Go", command=self.navigate).pack(side=tk.LEFT, padx=2, pady=5)
        
        # Content area with scrollbar
        content_frame = tk.Frame(self.window)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        scrollbar = tk.Scrollbar(content_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.content_area = tk.Text(
            content_frame,
            wrap=tk.WORD,
            font=("Arial", 10),
            yscrollcommand=scrollbar.set,
            bg="white",
            state=tk.DISABLED
        )
        self.content_area.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.content_area.yview)
        
        # Configure text tags for formatting
        self.content_area.tag_config("title", font=("Arial", 18, "bold"), foreground="#1a1a1a")
        self.content_area.tag_config("heading", font=("Arial", 14, "bold"), foreground="#2a2a2a")
        self.content_area.tag_config("link", font=("Arial", 10, "underline"), foreground="#0066cc")
        self.content_area.tag_config("normal", font=("Arial", 10))
        
        # Status bar
        self.status_bar = tk.Label(self.window, text="Ready", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Bind link clicking
        self.content_area.tag_bind("link", "<Button-1>", self.click_link)
        self.content_area.tag_bind("link", "<Enter>", lambda e: self.content_area.config(cursor="hand2"))
        self.content_area.tag_bind("link", "<Leave>", lambda e: self.content_area.config(cursor=""))
        
    def display_content(self, title, content):
        """Display content in the browser"""
        self.content_area.config(state=tk.NORMAL)
        self.content_area.delete(1.0, tk.END)
        
        # Add title
        self.content_area.insert(tk.END, title + "\n\n", "title")
        
        # Add content
        self.content_area.insert(tk.END, content, "normal")
        
        self.content_area.config(state=tk.DISABLED)
        
    def show_home(self):
        """Show the home page"""
        home_content = """Welcome to Python OS Web Browser!

This is a simple built-in web browser for the Python OS environment.

Features:
• Basic navigation (back, forward, reload)
• URL bar for page navigation
• Simple page rendering
• Link support

Quick Links:
• About Python OS
• Help & Documentation
• Settings

Note: This browser has limited functionality. For full web browsing, 
use an external web browser. You can open links in your system's 
default browser by entering a full URL (starting with http:// or https://)
and clicking Go.

Popular URLs you can try:
• https://www.python.org
• https://www.github.com
• https://www.wikipedia.org

Enter a URL in the address bar above to get started!
"""
        
        self.url_var.set("home://")
        self.display_content("Python OS Browser - Home", home_content)
        self.add_to_history("home://")
        self.status_bar.config(text="Home page loaded")
        
    def navigate(self):
        """Navigate to URL"""
        url = self.url_var.get().strip()
        
        if not url:
            return
            
        # Handle special URLs
        if url == "home://" or url == "":
            self.show_home()
            return
            
        if url.startswith("about:"):
            self.show_about()
            return
            
        if url.startswith("help:"):
            self.show_help()
            return
            
        # Handle external URLs
        if url.startswith("http://") or url.startswith("https://"):
            if messagebox.askyesno("Open External Browser", 
                                   f"Open {url} in your system's default web browser?"):
                try:
                    webbrowser.open(url)
                    self.status_bar.config(text=f"Opened {url} in external browser")
                except Exception as e:
                    messagebox.showerror("Error", f"Cannot open URL: {str(e)}")
            return
            
        # Try to add http:// if no protocol
        if not url.startswith(("http://", "https://", "home://", "about:", "help:")):
            url = "http://" + url
            self.url_var.set(url)
            self.navigate()
            return
            
        self.status_bar.config(text=f"Navigating to {url}...")
        
    def show_about(self):
        """Show about page"""
        about_content = """About Python OS Web Browser

Version: 1.0
Built with: Python and tkinter

This is a simple web browser included with Python OS.
It provides basic browsing functionality within the OS environment.

Features:
• Navigation controls (back, forward, reload)
• URL address bar
• Basic page rendering
• External browser integration
• History tracking

For full web browsing capabilities, external URLs will open
in your system's default web browser.

Python OS Browser is part of the Python OS project, which aims
to provide a simple operating system-like environment built
entirely in Python.
"""
        
        self.url_var.set("about:browser")
        self.display_content("About Python OS Browser", about_content)
        self.add_to_history("about:browser")
        self.status_bar.config(text="About page loaded")
        
    def show_help(self):
        """Show help page"""
        help_content = """Python OS Browser Help

Navigation:
• Use the Back and Forward buttons to navigate through history
• Click Reload to refresh the current page
• Click Home to return to the home page
• Enter a URL in the address bar and press Enter or click Go

Supported URLs:
• home:// - Home page
• about:browser - About this browser
• help:browser - This help page
• http://... or https://... - External websites (opens in system browser)

Tips:
• For external websites, you'll be prompted to open them in your 
  system's default browser
• The browser maintains a history of visited pages
• Use keyboard shortcuts where available

Limitations:
• This is a simple browser for demonstration purposes
• Full web rendering is not supported
• JavaScript and complex web features are not available
• For full web browsing, use a dedicated web browser

For more information about Python OS, visit the About page.
"""
        
        self.url_var.set("help:browser")
        self.display_content("Python OS Browser Help", help_content)
        self.add_to_history("help:browser")
        self.status_bar.config(text="Help page loaded")
        
    def add_to_history(self, url):
        """Add URL to history"""
        # Remove forward history when navigating to new page
        if self.history_index < len(self.history) - 1:
            self.history = self.history[:self.history_index + 1]
            
        self.history.append(url)
        self.history_index = len(self.history) - 1
        self.update_nav_buttons()
        
    def update_nav_buttons(self):
        """Update navigation button states"""
        self.back_btn.config(state=tk.NORMAL if self.history_index > 0 else tk.DISABLED)
        self.forward_btn.config(state=tk.NORMAL if self.history_index < len(self.history) - 1 else tk.DISABLED)
        
    def go_back(self):
        """Go back in history"""
        if self.history_index > 0:
            self.history_index -= 1
            url = self.history[self.history_index]
            self.url_var.set(url)
            self.reload()
            
    def go_forward(self):
        """Go forward in history"""
        if self.history_index < len(self.history) - 1:
            self.history_index += 1
            url = self.history[self.history_index]
            self.url_var.set(url)
            self.reload()
            
    def reload(self):
        """Reload current page"""
        url = self.url_var.get()
        if url == "home://":
            self.show_home()
        elif url == "about:browser":
            self.show_about()
        elif url == "help:browser":
            self.show_help()
            
    def click_link(self, event):
        """Handle link click"""
        # Get the clicked text
        index = self.content_area.index("@%s,%s" % (event.x, event.y))
        # For now, just show a message
        messagebox.showinfo("Link", "Link clicked! In a full browser, this would navigate to another page.")
