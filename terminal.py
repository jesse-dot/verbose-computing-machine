#!/usr/bin/env python3
"""
Terminal for Python OS
Command-line interface with Linux-like commands
"""

import tkinter as tk
from tkinter import ttk
import os
import subprocess
from pathlib import Path
import shutil
import platform


class Terminal:
    """Terminal application with Linux-like commands"""
    
    def __init__(self, parent):
        self.window = tk.Toplevel(parent)
        self.window.title("Terminal")
        self.window.geometry("800x500")
        
        self.current_dir = Path.home()
        self.command_history = []
        self.history_index = -1
        
        # Create UI
        self.create_ui()
        
        # Show welcome message
        self.show_welcome()
        
    def create_ui(self):
        """Create the terminal UI"""
        # Terminal output area
        output_frame = tk.Frame(self.window)
        output_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        scrollbar = tk.Scrollbar(output_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.output_area = tk.Text(
            output_frame,
            bg="black",
            fg="#00ff00",
            font=("Courier", 10),
            insertbackground="white",
            yscrollcommand=scrollbar.set,
            wrap=tk.WORD
        )
        self.output_area.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.output_area.yview)
        
        # Input area
        input_frame = tk.Frame(self.window, bg="black")
        input_frame.pack(fill=tk.X, padx=5, pady=5)
        
        self.prompt_label = tk.Label(
            input_frame,
            text=self.get_prompt(),
            bg="black",
            fg="#00ff00",
            font=("Courier", 10)
        )
        self.prompt_label.pack(side=tk.LEFT)
        
        self.input_entry = tk.Entry(
            input_frame,
            bg="black",
            fg="#00ff00",
            font=("Courier", 10),
            insertbackground="white"
        )
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.input_entry.bind('<Return>', self.execute_command)
        self.input_entry.bind('<Up>', self.history_up)
        self.input_entry.bind('<Down>', self.history_down)
        self.input_entry.focus()
        
    def get_prompt(self):
        """Get the command prompt"""
        return f"{os.getlogin()}@python-os:{self.current_dir}$ "
        
    def show_welcome(self):
        """Show welcome message"""
        welcome = f"""Python OS Terminal v1.0
Type 'help' for a list of commands.
Current directory: {self.current_dir}

"""
        self.write_output(welcome)
        
    def write_output(self, text, color="#00ff00"):
        """Write text to output area"""
        self.output_area.config(state=tk.NORMAL)
        self.output_area.insert(tk.END, text)
        self.output_area.see(tk.END)
        self.output_area.config(state=tk.DISABLED)
        
    def execute_command(self, event=None):
        """Execute the entered command"""
        command = self.input_entry.get().strip()
        
        if not command:
            return
            
        # Add to history
        self.command_history.append(command)
        self.history_index = len(self.command_history)
        
        # Show command in output
        self.write_output(f"{self.get_prompt()}{command}\n")
        
        # Clear input
        self.input_entry.delete(0, tk.END)
        
        # Parse and execute command
        parts = command.split()
        cmd = parts[0].lower()
        args = parts[1:] if len(parts) > 1 else []
        
        try:
            if cmd == "help":
                self.cmd_help()
            elif cmd == "clear" or cmd == "cls":
                self.cmd_clear()
            elif cmd == "pwd":
                self.cmd_pwd()
            elif cmd == "cd":
                self.cmd_cd(args)
            elif cmd == "ls" or cmd == "dir":
                self.cmd_ls(args)
            elif cmd == "mkdir":
                self.cmd_mkdir(args)
            elif cmd == "touch":
                self.cmd_touch(args)
            elif cmd == "rm":
                self.cmd_rm(args)
            elif cmd == "cat":
                self.cmd_cat(args)
            elif cmd == "echo":
                self.cmd_echo(args)
            elif cmd == "cp":
                self.cmd_cp(args)
            elif cmd == "mv":
                self.cmd_mv(args)
            elif cmd == "find":
                self.cmd_find(args)
            elif cmd == "whoami":
                self.cmd_whoami()
            elif cmd == "date":
                self.cmd_date()
            elif cmd == "uname":
                self.cmd_uname()
            elif cmd == "exit" or cmd == "quit":
                self.window.destroy()
            else:
                # Try to execute as system command
                self.cmd_system(command)
        except Exception as e:
            self.write_output(f"Error: {str(e)}\n", "#ff0000")
            
        # Update prompt
        self.prompt_label.config(text=self.get_prompt())
        
    def cmd_help(self):
        """Show help message"""
        help_text = """Available commands:

File & Directory:
  ls, dir [path]    - List directory contents
  cd [path]         - Change directory
  pwd               - Print working directory
  mkdir <name>      - Create directory
  touch <file>      - Create empty file
  rm <file>         - Remove file or directory
  cp <src> <dst>    - Copy file
  mv <src> <dst>    - Move/rename file
  cat <file>        - Display file contents
  find <pattern>    - Find files by name pattern

System:
  echo <text>       - Print text
  whoami            - Print current user
  date              - Display current date/time
  uname             - Display system information
  clear, cls        - Clear terminal
  help              - Show this help
  exit, quit        - Close terminal

Note: You can also run system commands directly.

"""
        self.write_output(help_text)
        
    def cmd_clear(self):
        """Clear the terminal"""
        self.output_area.config(state=tk.NORMAL)
        self.output_area.delete(1.0, tk.END)
        self.output_area.config(state=tk.DISABLED)
        
    def cmd_pwd(self):
        """Print working directory"""
        self.write_output(f"{self.current_dir}\n")
        
    def cmd_cd(self, args):
        """Change directory"""
        if not args:
            # Go to home directory
            self.current_dir = Path.home()
        else:
            path = args[0]
            if path == "..":
                self.current_dir = self.current_dir.parent
            elif path == "~":
                self.current_dir = Path.home()
            else:
                new_path = (self.current_dir / path).resolve()
                if new_path.is_dir():
                    self.current_dir = new_path
                else:
                    self.write_output(f"cd: {path}: No such directory\n")
                    
    def cmd_ls(self, args):
        """List directory contents"""
        path = self.current_dir
        if args:
            target = self.current_dir / args[0]
            if target.exists():
                path = target
                
        if path.is_file():
            self.write_output(f"{path.name}\n")
            return
            
        try:
            items = sorted(path.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
            for item in items:
                if item.is_dir():
                    self.write_output(f"{item.name}/\n", "#00ffff")
                else:
                    self.write_output(f"{item.name}\n")
            self.write_output("\n")
        except PermissionError:
            self.write_output(f"ls: cannot access '{path}': Permission denied\n")
            
    def cmd_mkdir(self, args):
        """Create directory"""
        if not args:
            self.write_output("mkdir: missing operand\n")
            return
            
        for name in args:
            path = self.current_dir / name
            path.mkdir(exist_ok=True)
            self.write_output(f"Created directory: {name}\n")
            
    def cmd_touch(self, args):
        """Create empty file"""
        if not args:
            self.write_output("touch: missing operand\n")
            return
            
        for name in args:
            path = self.current_dir / name
            path.touch()
            self.write_output(f"Created file: {name}\n")
            
    def cmd_rm(self, args):
        """Remove file or directory"""
        if not args:
            self.write_output("rm: missing operand\n")
            return
            
        for name in args:
            path = self.current_dir / name
            if path.is_file():
                path.unlink()
                self.write_output(f"Removed: {name}\n")
            elif path.is_dir():
                shutil.rmtree(path)
                self.write_output(f"Removed directory: {name}\n")
            else:
                self.write_output(f"rm: {name}: No such file or directory\n")
                
    def cmd_cat(self, args):
        """Display file contents"""
        if not args:
            self.write_output("cat: missing operand\n")
            return
            
        for name in args:
            path = self.current_dir / name
            if path.is_file():
                try:
                    content = path.read_text()
                    self.write_output(content)
                    if not content.endswith('\n'):
                        self.write_output('\n')
                except Exception as e:
                    self.write_output(f"cat: {name}: {str(e)}\n")
            else:
                self.write_output(f"cat: {name}: No such file\n")
                
    def cmd_echo(self, args):
        """Print text"""
        text = ' '.join(args)
        self.write_output(f"{text}\n")
        
    def cmd_cp(self, args):
        """Copy file"""
        if len(args) < 2:
            self.write_output("cp: missing source or destination\n")
            return
            
        src = self.current_dir / args[0]
        dst = self.current_dir / args[1]
        
        if src.is_file():
            shutil.copy2(src, dst)
            self.write_output(f"Copied: {args[0]} -> {args[1]}\n")
        elif src.is_dir():
            try:
                # dirs_exist_ok parameter added in Python 3.8
                import sys
                if sys.version_info >= (3, 8):
                    shutil.copytree(src, dst, dirs_exist_ok=True)
                else:
                    shutil.copytree(src, dst)
                self.write_output(f"Copied directory: {args[0]} -> {args[1]}\n")
            except Exception as e:
                self.write_output(f"cp: {str(e)}\n")
        else:
            self.write_output(f"cp: {args[0]}: No such file or directory\n")
            
    def cmd_mv(self, args):
        """Move/rename file"""
        if len(args) < 2:
            self.write_output("mv: missing source or destination\n")
            return
            
        src = self.current_dir / args[0]
        dst = self.current_dir / args[1]
        
        if src.exists():
            shutil.move(src, dst)
            self.write_output(f"Moved: {args[0]} -> {args[1]}\n")
        else:
            self.write_output(f"mv: {args[0]}: No such file or directory\n")
            
    def cmd_find(self, args):
        """Find files by pattern"""
        if not args:
            self.write_output("find: missing pattern\n")
            return
            
        pattern = args[0]
        matches = list(self.current_dir.rglob(pattern))
        
        if matches:
            for match in matches:
                rel_path = match.relative_to(self.current_dir)
                self.write_output(f"{rel_path}\n")
        else:
            self.write_output(f"No files matching '{pattern}' found\n")
            
    def cmd_whoami(self):
        """Print current user"""
        try:
            user = os.getlogin()
            self.write_output(f"{user}\n")
        except (OSError, AttributeError):
            self.write_output(f"{os.environ.get('USER', 'unknown')}\n")
            
    def cmd_date(self):
        """Display current date/time"""
        import datetime
        now = datetime.datetime.now()
        self.write_output(f"{now.strftime('%a %b %d %H:%M:%S %Y')}\n")
        
    def cmd_uname(self):
        """Display system information"""
        info = f"{platform.system()} {platform.release()} {platform.machine()}\n"
        self.write_output(info)
        
    def cmd_system(self, command):
        """Execute system command"""
        try:
            result = subprocess.run(
                command,
                shell=True,
                cwd=self.current_dir,
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.stdout:
                self.write_output(result.stdout)
            if result.stderr:
                self.write_output(result.stderr, "#ff6600")
                
        except subprocess.TimeoutExpired:
            self.write_output("Command timed out\n")
        except Exception as e:
            self.write_output(f"{command}: command not found\n")
            
    def history_up(self, event):
        """Navigate up in command history"""
        if self.history_index > 0:
            self.history_index -= 1
            self.input_entry.delete(0, tk.END)
            self.input_entry.insert(0, self.command_history[self.history_index])
            
    def history_down(self, event):
        """Navigate down in command history"""
        if self.history_index < len(self.command_history) - 1:
            self.history_index += 1
            self.input_entry.delete(0, tk.END)
            self.input_entry.insert(0, self.command_history[self.history_index])
        elif self.history_index == len(self.command_history) - 1:
            self.history_index = len(self.command_history)
            self.input_entry.delete(0, tk.END)
