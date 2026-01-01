# Python OS - A Simple Operating System in Python

A graphical operating system-like environment built entirely with Python and tkinter, featuring a desktop, file manager, text editor, web browser, and terminal.

## Features

### 🖥️ Desktop Environment
- Clean, modern desktop interface with taskbar
- Application launcher with Start menu
- Desktop icons for quick access
- Real-time clock display
- Window management

### 📁 File Manager
- Browse files and directories
- Create, delete, rename, and copy files/folders
- Navigate with familiar UI controls
- File size display
- Double-click to open files in text editor

### 📝 Text Editor
- Create and edit text files
- Syntax highlighting-ready interface
- Full menu bar with File and Edit menus
- Undo/Redo support
- Find and replace capabilities
- Keyboard shortcuts (Ctrl+S, Ctrl+O, etc.)
- Line and column display

### 🌐 Web Browser
- Simple built-in browser interface
- Navigation controls (back, forward, reload, home)
- URL bar for page navigation
- Built-in pages (home, about, help)
- External browser integration for full web pages
- History tracking

### ⌨️ Terminal
- Command-line interface with Linux-like commands
- Supported commands:
  - **File operations**: `ls`, `cd`, `pwd`, `mkdir`, `touch`, `rm`, `cp`, `mv`, `cat`
  - **System**: `whoami`, `date`, `uname`, `echo`, `clear`
  - **Utilities**: `find`, `help`
- Command history (use arrow keys)
- Colored output
- System command execution

## Requirements

- Python 3.6 or higher
- tkinter (usually included with Python)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/jesse-dot/verbose-computing-machine.git
cd verbose-computing-machine
```

2. No additional dependencies needed! tkinter comes with Python.

## Usage

Run the Python OS:

```bash
python3 python_os.py
```

Or make it executable and run:

```bash
chmod +x python_os.py
./python_os.py
```

## Navigation

### Desktop
- Click on desktop icons to launch applications
- Use the Start menu (bottom-left) for application launcher
- View current time in the taskbar (bottom-right)

### File Manager
- **Up**: Navigate to parent directory
- **Home**: Go to home directory
- **Refresh**: Reload current directory
- **Double-click**: Open folder or file
- Use action buttons to create, delete, rename, or copy items

### Text Editor
- **File Menu**: New, Open, Save, Save As
- **Edit Menu**: Undo, Redo, Cut, Copy, Paste, Select All
- **View Menu**: Increase/Decrease font size
- Supports common keyboard shortcuts

### Web Browser
- Enter URLs in the address bar
- Use navigation buttons to browse
- External URLs open in system browser
- Try internal pages: `home://`, `about:browser`, `help:browser`

### Terminal
- Type `help` to see available commands
- Use arrow keys to navigate command history
- Type `exit` or `quit` to close terminal

## Project Structure

```
verbose-computing-machine/
├── python_os.py        # Main entry point
├── desktop.py          # Desktop environment
├── file_manager.py     # File browser application
├── text_editor.py      # Text editing application
├── web_browser.py      # Web browser application
├── terminal.py         # Terminal emulator
├── requirements.txt    # Dependencies (none needed!)
└── README.md          # This file
```

## Screenshots

Launch the application to see:
- Desktop with icons and taskbar
- File Manager browsing your files
- Text Editor with syntax-ready interface
- Web Browser with navigation
- Terminal with command-line interface

## Known Limitations

- Web browser has limited rendering (uses text display)
- Some system commands may not work on all platforms
- File operations follow Python's capabilities
- Not a real operating system (runs within your OS)

## Future Enhancements

- Settings/preferences panel
- Application theming
- More built-in utilities
- Multi-window support
- Task manager
- System tray notifications

## Contributing

Feel free to fork, modify, and submit pull requests!

## License

This project is open source and available for educational purposes.

## Credits

Built with Python 3 and tkinter. Created as a demonstration of building GUI applications with Python's standard library.