#!/bin/bash
# Installation verification script for Python OS

echo "======================================================================"
echo "Python OS - Installation Verification"
echo "======================================================================"
echo ""

# Check Python version
echo "Checking Python version..."
PYTHON_VERSION=$(python3 --version 2>&1)
if [ $? -eq 0 ]; then
    echo "✓ Python is installed: $PYTHON_VERSION"
else
    echo "✗ Python 3 is not installed"
    exit 1
fi

# Check tkinter
echo ""
echo "Checking tkinter availability..."
python3 -c "import tkinter" 2>/dev/null
if [ $? -eq 0 ]; then
    echo "✓ tkinter is available"
else
    echo "✗ tkinter is not available"
    echo "  Install with: sudo apt-get install python3-tk (Ubuntu/Debian)"
    echo "            or: brew install python-tk (macOS)"
    exit 1
fi

# Check all modules
echo ""
echo "Verifying Python OS modules..."
for module in python_os desktop file_manager text_editor web_browser terminal; do
    if [ -f "${module}.py" ]; then
        python3 -m py_compile "${module}.py" 2>/dev/null
        if [ $? -eq 0 ]; then
            echo "✓ ${module}.py - OK"
        else
            echo "✗ ${module}.py - Syntax error"
            exit 1
        fi
    else
        echo "✗ ${module}.py - Not found"
        exit 1
    fi
done

echo ""
echo "======================================================================"
echo "✓ Python OS is ready to run!"
echo "======================================================================"
echo ""
echo "To start Python OS, run:"
echo "  python3 python_os.py"
echo ""
echo "For more information, see:"
echo "  - README.md for installation and usage"
echo "  - VISUAL_GUIDE.md for UI screenshots"
echo "  - FEATURES.md for detailed feature list"
echo ""
