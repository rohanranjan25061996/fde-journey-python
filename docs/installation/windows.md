# Python Installation Guide – Windows

This guide explains how to install Python, Visual Studio Code, and the Python extension on Windows 10 and Windows 11.

By the end of this guide, you will be able to write and execute your first Python program using VS Code.

## 1. Install Python

### Step 1: Download Python

Visit the official Python website:

https://www.python.org/downloads/windows/

Download a stable Python 3 release compatible with your Windows version.

### Step 2: Install Python

1. Open the downloaded installer.
2. Enable **Add python.exe to PATH** if the installer provides this option.
3. Click Install Now.
4. Wait for the installation to complete.
5. Close the installer.

**Important:** Adding Python to PATH allows you to execute Python commands from the terminal.

### Step 3: Verify Python Installation

Open Command Prompt or PowerShell.

Run:

```powershell
python --version
```

You should see output similar to:

```text
Python 3.x.x
```

Also verify pip:

```powershell
python -m pip --version
```

If the `python` command is unavailable, try:

```powershell
py --version
```

If Python is installed but not recognized, check your PATH configuration or Windows App Execution Aliases.

## 2. Install Visual Studio Code

### Step 1: Download VS Code

Visit:

https://code.visualstudio.com/Download

Download the Windows installer.

### Step 2: Install VS Code

1. Run the downloaded installer.
2. Accept the license agreement.
3. Follow the installation instructions.
4. Complete the installation.
5. Open Visual Studio Code.

## 3. Install the Python Extension

1. Open VS Code.
2. Click the Extensions icon in the sidebar.
3. Search for `Python`.
4. Find the Python extension published by Microsoft.
5. Click Install.

Official extension:

https://marketplace.visualstudio.com/items?itemName=ms-python.python

## 4. Create Your First Python Project

Create a folder:

```text
fde-python-learning
```

Open this folder in VS Code.

Create a new file:

```text
hello.py
```

Add the following code:

```python
print("Hello, FDE Journey!")
print("Python is successfully installed!")
```

## 5. Run Your First Python Program

Open the integrated terminal in VS Code:

**Shortcut:** Ctrl + `

Run:

```powershell
python hello.py
```

Expected output:

```text
Hello, FDE Journey!
Python is successfully installed!
```

You can also use the Run Python File button in VS Code.

## 6. Select Python Interpreter in VS Code

If VS Code does not automatically detect Python:

1. Press `Ctrl + Shift + P`.
2. Search for `Python: Select Interpreter`.
3. Select your installed Python 3 interpreter.

The selected interpreter will be used for running and debugging Python programs.

## 7. Common Issues

### Issue 1: Python is not recognized

Error:

```text
'python' is not recognized as an internal or external command
```

Solution:

- Reinstall Python and enable Add Python to PATH.
- Restart your terminal.
- Alternatively, try:

```powershell
py --version
```

### Issue 2: VS Code cannot find Python

Solution:

1. Open Command Palette.
2. Select Python: Select Interpreter.
3. Choose your installed Python version.

### Issue 3: pip is not recognized

Try:

```powershell
python -m pip --version
```

To install or upgrade pip:

```powershell
python -m pip install --upgrade pip
```

## 8. Verify Your Environment

Run these commands:

```powershell
python --version
python -m pip --version
```

If both commands work, your Python environment is ready.

## 🎉 Congratulations!

You have successfully installed Python and VS Code on Windows.

You are now ready to start learning Python with FDE Journey.

**Next:** [Python Fundamentals](../../01-python-fundamentals/)

## Official Resources

- Python Downloads: https://www.python.org/downloads/windows/
- Python Documentation: https://docs.python.org/3/
- VS Code Download: https://code.visualstudio.com/Download
- VS Code Python Tutorial: https://code.visualstudio.com/docs/python/python-tutorial