# Python Installation Guide – macOS

This guide explains how to install Python, Visual Studio Code, and the Python extension on macOS.

It covers both Apple Silicon Macs (M1, M2, M3, M4, etc.) and Intel-based Macs.

## 1. Check Your macOS Architecture

Open Terminal.

Run:

```bash
uname -m
```

Possible outputs:

- `arm64` – Apple Silicon Mac.
- `x86_64` – Intel Mac.

This information can help when choosing compatible software installers.

## 2. Install Python

### Option A: Install Using the Official Python Installer

1. Visit the official Python website:

   https://www.python.org/downloads/macos/

2. Download the latest stable Python 3 installer compatible with your Mac.
3. Open the downloaded `.pkg` file.
4. Follow the installation instructions.
5. Complete the installation.

### Option B: Install Using Homebrew

If Homebrew is already installed, open Terminal and run:

```bash
brew install python
```

If Homebrew is not installed, follow its official installation instructions:

https://brew.sh/

### Verify Python Installation

Run:

```bash
python3 --version
```

Expected output:

```text
Python 3.x.x
```

Verify pip:

```bash
python3 -m pip --version
```

## 3. Install Visual Studio Code

### Step 1: Download VS Code

Visit:

https://code.visualstudio.com/Download

Download the macOS version compatible with your Mac.

### Step 2: Install VS Code

1. Open the downloaded archive.
2. Move Visual Studio Code to the Applications folder.
3. Open Visual Studio Code.

## 4. Enable the VS Code Terminal Command (Optional)

To open VS Code directly from Terminal:

1. Open VS Code.
2. Press `Cmd + Shift + P`.
3. Search for `Shell Command: Install 'code' command in PATH`.
4. Select the command.

Now you can open a project using:

```bash
code .
```

## 5. Install the Python Extension

1. Open VS Code.
2. Click Extensions.
3. Search for `Python`.
4. Install the extension published by Microsoft.

Official extension:

https://marketplace.visualstudio.com/items?itemName=ms-python.python

## 6. Create Your First Python Project

Create a folder:

```bash
mkdir fde-python-learning
cd fde-python-learning
```

Open the folder in VS Code:

```bash
code .
```

Create a file:

```text
hello.py
```

Add:

```python
print("Hello, FDE Journey!")
print("Python is successfully installed!")
```

## 7. Run Your First Python Program

Open the integrated terminal in VS Code.

Shortcut:

`Control + ``

Run:

```bash
python3 hello.py
```

Expected output:

```text
Hello, FDE Journey!
Python is successfully installed!
```

## 8. Select Python Interpreter

If VS Code cannot automatically detect Python:

1. Press `Cmd + Shift + P`.
2. Search for `Python: Select Interpreter`.
3. Select your installed Python 3 interpreter.

## 9. Optional: Create a Virtual Environment

Virtual environments help isolate project dependencies.

From your project directory:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

After activation, your terminal should show something similar to:

```text
(.venv)
```

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

To deactivate:

```bash
deactivate
```

## 10. Common Issues

### Issue 1: python command not found

On macOS, use:

```bash
python3 --version
```

Instead of:

```bash
python --version
```

### Issue 2: Homebrew command not found

Install Homebrew using its official instructions:

https://brew.sh/

Alternatively, use the official Python installer.

### Issue 3: VS Code cannot find Python

1. Open Command Palette.
2. Select Python: Select Interpreter.
3. Choose the correct Python installation.

### Issue 4: Permission problems when installing packages

Prefer using a virtual environment instead of installing packages globally.

## 11. Verify Your Environment

Run:

```bash
python3 --version
python3 -m pip --version
```

If both commands work, your environment is ready.

## 🎉 Congratulations!

You have successfully installed Python and VS Code on macOS.

You are ready to start learning Python with FDE Journey.

**Next:** [Python Fundamentals](../../01-python-fundamentals/)

## Official Resources

- Python Downloads: https://www.python.org/downloads/macos/
- Python Documentation: https://docs.python.org/3/
- Homebrew: https://brew.sh/
- VS Code Download: https://code.visualstudio.com/Download
- VS Code Python Tutorial: https://code.visualstudio.com/docs/python/python-tutorial