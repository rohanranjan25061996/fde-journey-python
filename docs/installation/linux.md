# Python Installation Guide – Linux

This guide explains how to install Python, Visual Studio Code, and the Python extension on Linux.

Ubuntu is used as the primary example. Other Linux distributions may require different package managers and installation commands.

## 1. Check Your Linux Distribution

Open Terminal.

Run:

```bash
cat /etc/os-release
```

This displays information about your Linux distribution.

The following instructions primarily target Ubuntu and Ubuntu-based distributions.

## 2. Install Python

Update your package lists:

```bash
sudo apt update
```

Install Python 3:

```bash
sudo apt install python3
```

Install pip:

```bash
sudo apt install python3-pip
```

Install virtual environment support:

```bash
sudo apt install python3-venv
```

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

### Option A: Download the Official Package

Visit:

https://code.visualstudio.com/Download

For Ubuntu/Debian-based distributions, download the `.deb` package.

Install it using:

```bash
sudo apt install ./<downloaded-file>.deb
```

Replace `<downloaded-file>` with the actual downloaded filename.

### Option B: Install Using Snap

If Snap is available:

```bash
sudo snap install --classic code
```

Verify installation:

```bash
code --version
```

## 4. Install the Python Extension

1. Open VS Code.
2. Click Extensions.
3. Search for `Python`.
4. Install the extension published by Microsoft.

Official extension:

https://marketplace.visualstudio.com/items?itemName=ms-python.python

## 5. Create Your First Python Project

Create a project folder:

```bash
mkdir fde-python-learning
cd fde-python-learning
```

Open it in VS Code:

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

## 6. Run Your First Python Program

Open the integrated VS Code terminal.

Run:

```bash
python3 hello.py
```

Expected output:

```text
Hello, FDE Journey!
Python is successfully installed!
```

## 7. Select Python Interpreter

If VS Code cannot detect Python:

1. Press `Ctrl + Shift + P`.
2. Search for `Python: Select Interpreter`.
3. Select the installed Python 3 interpreter.

## 8. Create a Virtual Environment

Virtual environments are recommended for Python projects.

From your project directory:

```bash
python3 -m venv .venv
```

Activate the environment:

```bash
source .venv/bin/activate
```

Your terminal should now show:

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

## 9. Common Issues

### Issue 1: Python command not found

On Linux, use:

```bash
python3 --version
```

Instead of:

```bash
python --version
```

### Issue 2: pip installation problems

On Ubuntu:

```bash
sudo apt install python3-pip
```

When installing project dependencies, use a virtual environment.

### Issue 3: Permission denied

Avoid using sudo with pip to install packages into your system Python.

Create and activate a virtual environment instead.

### Issue 4: VS Code cannot find Python

1. Open Command Palette.
2. Select Python: Select Interpreter.
3. Choose your installed Python interpreter.

## 10. Verify Your Environment

Run:

```bash
python3 --version
python3 -m pip --version
```

If both commands work, your Python environment is ready.

## 🎉 Congratulations!

You have successfully installed Python and VS Code on Linux.

You are now ready to start learning Python with FDE Journey.

**Next:** [Python Fundamentals](../../01-python-fundamentals/)

## Official Resources

- Python Downloads: https://www.python.org/downloads/
- Python Documentation: https://docs.python.org/3/
- VS Code Download: https://code.visualstudio.com/Download
- VS Code Python Tutorial: https://code.visualstudio.com/docs/python/python-tutorial