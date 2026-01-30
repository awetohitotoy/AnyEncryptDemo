# AnyEncrypt

[English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md)

**Simple, Secure, Professional Python Encryption Solution**

AnyEncrypt is a well-known, easy-to-use Python encryption program and library that provides a secure and reliable encryption experience for developers and regular users. Whether protecting sensitive text, encrypting files, or integrating encryption capabilities into projects, AnyEncrypt is quick to get started with and reliable to use.

This project is a usage demonstration of [AnyEncrypt](https://pypi.org/project/anyencrypt/), showing how to perform text and file encryption/decryption operations on different operating systems.

## Table of Contents

- [Why Choose AnyEncrypt?](#why-choose-anyencrypt)
- [Quick Start](#quick-start)
- [Installation Guide](#installation-guide)
  - [Mac Users](#mac-users)
  - [Linux Users](#linux-users)
  - [Windows Users](#windows-users)
- [Use Cases](#use-cases)
- [Usage](#usage)
  - [Command Line Mode](#command-line-mode)
  - [Python API Mode](#python-api-mode)
- [Demo Program](#demo-program)
- [FAQ](#faq)

## Why Choose AnyEncrypt?

AnyEncrypt is a professional command-line encryption tool that has been widely used in personal data protection and enterprise sensitive information encryption scenarios, combining ease of use with security.

### Core Features

🎯 **Zero Learning Curve**
- Interactive guided operations, no need to memorize complex commands
- Friendly prompts, step-by-step encryption and decryption
- Suitable for both technical and non-technical users

🔐 **Enterprise-Grade Security**
- Based on cryptography library's Fernet encryption (symmetric encryption)
- Uses AES-128 and HMAC message authentication
- Secure password input, no command history records

⚡ **Powerful Features**
- Supports quick text encryption and decryption
- Supports any file type encryption
- Provides both CLI command line and Python API interfaces
- Custom passwords, complete control over data security

🌍 **Cross-Platform Support**
- Compatible with Mac, Linux, and Windows
- Simple pip installation, ready to use out of the box

## Quick Start

### Get Started in One Minute

Just three steps to start encrypting your data:

**Step 1: Install**
```bash
pip install anyencrypt
```

**Step 2: Run**
```bash
anyencrypt
```

**Step 3: Follow the Prompts**
The program will automatically guide you through encryption or decryption operations.

## Installation Guide

### Mac Users

#### Check Python Environment

First, check your Python version:

```bash
python3 --version
```

macOS usually comes with Python 3, but starting from macOS 12.3, Python 2 is no longer pre-installed.

#### Install AnyEncrypt

**Method 1: Direct Installation (Try This First)**

```bash
pip3 install anyencrypt
```

**Possible Issues:**

If you encounter the following errors during installation:
- `error: externally-managed-environment`
- Permission denied
- System protection restrictions

This is because macOS system Python environment is protected and does not allow direct installation of third-party packages.

**Method 2: Using Virtual Environment (Recommended)**

Virtual environments avoid system Python environment restrictions and are considered best practice:

##### 1. Create a Virtual Environment

```bash
# Create a virtual environment named venv
python3 -m venv venv
```

##### 2. Activate the Virtual Environment

```bash
# Activate the virtual environment
source venv/bin/activate
```

After activation, `(venv)` will appear before your command prompt, indicating you're in the virtual environment.

##### 3. Install AnyEncrypt in the Virtual Environment

```bash
# Now you can safely install
pip install anyencrypt
```

##### 4. Use AnyEncrypt

Within the virtual environment, use the `anyencrypt` command directly:

```bash
# Interactive mode
anyencrypt

# Encrypt text
anyencrypt encrypt -t "Hello World"

# Encrypt file
anyencrypt encrypt -f secret.txt

# Decrypt file
anyencrypt decrypt -f secret.encrypted
```

##### 5. Deactivate the Virtual Environment

When finished, you can deactivate the virtual environment:

```bash
deactivate
```

**Tip:** Next time you want to use it, you'll need to activate the virtual environment again: `source venv/bin/activate`

#### Use AnyEncrypt (Method 1: When Direct Installation Succeeds)

```bash
# Interactive mode
anyencrypt

# Encrypt text
anyencrypt encrypt -t "Hello World"

# Encrypt file
anyencrypt encrypt -f secret.txt

# Decrypt file
anyencrypt decrypt -f secret.encrypted
```

### Linux Users

#### Check if Python is Installed

```bash
python3 --version
```

#### Install Python (if not installed)

**Ubuntu/Debian:**

```bash
sudo apt update
sudo apt install python3 python3-pip
```

**CentOS/RHEL:**

```bash
sudo yum install python3 python3-pip
```

**Fedora:**

```bash
sudo dnf install python3 python3-pip
```

**Arch Linux:**

```bash
sudo pacman -S python python-pip
```

#### Install AnyEncrypt

```bash
pip3 install anyencrypt
```

Or install in user mode (if you don't have root permissions):

```bash
pip3 install --user anyencrypt
```

#### Use AnyEncrypt

```bash
# Interactive mode
anyencrypt

# Encrypt text
anyencrypt encrypt -t "Hello World"

# Encrypt file
anyencrypt encrypt -f secret.txt

# Decrypt file
anyencrypt decrypt -f secret.encrypted
```

### Windows Users

#### Method 1: Python Already Installed

##### 1. Check if Python is Installed

Open Command Prompt (CMD) or PowerShell and type:

```cmd
python --version
```

Or

```cmd
python3 --version
```

If it displays a Python version number (needs >= 3.8), it's already installed.

##### 2. Install AnyEncrypt

```cmd
pip install anyencrypt
```

Or

```cmd
python -m pip install anyencrypt
```

##### 3. Use AnyEncrypt

```cmd
# Interactive mode
anyencrypt

# Encrypt text
anyencrypt encrypt -t "Hello World"

# Encrypt file
anyencrypt encrypt -f secret.txt

# Decrypt file
anyencrypt decrypt -f secret.encrypted
```

#### Method 2: Python Not Installed

##### 1. Download and Install Python

1. Visit [Python Official Website](https://www.python.org/downloads/windows/)
2. Download the latest Python 3.x installer (recommend 3.12 or higher)
3. Run the installer
4. **Important:** Check the "Add Python to PATH" option
5. Click "Install Now" to complete installation

##### 2. Verify Installation

Open a new Command Prompt window and type:

```cmd
python --version
pip --version
```

If version numbers are displayed, installation was successful.

##### 3. Install AnyEncrypt

```cmd
pip install anyencrypt
```

##### 4. Use AnyEncrypt

```cmd
anyencrypt
```

#### Method 3: Using Standalone Executable (No Python Required)

**Note:** Standalone executable coming soon!

If you don't want to install Python, you can directly download and use the standalone exe file:

##### 1. Download AnyEncrypt.exe

Download link: (to be added)

##### 2. How to Use

Double-click `AnyEncrypt.exe` to run, or use it in the command line:

```cmd
# Interactive mode
AnyEncrypt.exe

# Encrypt text
AnyEncrypt.exe encrypt -t "Hello World"

# Encrypt file
AnyEncrypt.exe encrypt -f secret.txt

# Decrypt file
AnyEncrypt.exe decrypt -f secret.encrypted
```

**Tip:** It's recommended to place AnyEncrypt.exe in a directory included in the system PATH environment variable, or use it in the file's directory.

## Use Cases

AnyEncrypt is suitable for various data protection scenarios:

- 📄 **Sensitive Document Encryption** - Contracts, agreements, personal privacy files
- 🔑 **Password and Key Protection** - API keys, database passwords, configuration files
- 💼 **Enterprise Data Security** - Customer information, financial data, business secrets
- 🌐 **Data Transmission Protection** - Encrypt before secure transmission, prevent leakage
- 💻 **Developer Tool** - Integrate encryption capabilities into applications

## Usage

### Command Line Mode

#### Interactive Mode (Simplest)

```bash
anyencrypt
```

The program will guide you through all operations.

#### Encrypt Text

```bash
# Interactive password input (recommended, not saved in command history)
anyencrypt encrypt -t "Hello World"

# Directly specify password (not recommended, will be in command history)
anyencrypt encrypt -t "Hello World" -p yourpassword
```

#### Decrypt Text

```bash
anyencrypt decrypt -t "gAAAAAB..."
```

#### Encrypt File

```bash
# Encrypt file, automatically generate output filename (original filename.encrypted)
anyencrypt encrypt -f secret.txt

# Specify output filename
anyencrypt encrypt -f secret.txt -o secret.enc
```

#### Decrypt File

```bash
# Decrypt file, automatically generate output filename
anyencrypt decrypt -f secret.encrypted

# Specify output filename
anyencrypt decrypt -f secret.encrypted -o secret.txt
```

#### View Help

```bash
anyencrypt --help
anyencrypt encrypt --help
anyencrypt decrypt --help
```

### Python API Mode

In addition to the command-line tool, you can also use AnyEncrypt in Python code:

```python
from anyencrypt import encrypt_text, decrypt_text, encrypt_file, decrypt_file

# 加密文本
encrypted = encrypt_text("Hello World", "your-password")
print(encrypted)

# 解密文本
decrypted = decrypt_text(encrypted, "your-password")
print(decrypted)

# 加密文件
encrypt_file("input.txt", "output.encrypted", "your-password")

# 解密文件
decrypt_file("output.encrypted", "decrypted.txt", "your-password")
```

## Demo Program

This project includes a complete demo program `demo.py` that demonstrates various ways to use AnyEncrypt.

### Run Demo Program

```bash
python demo.py
```

Or

```bash
python3 demo.py
```

### Demo Program Contents

1. **Text Encryption and Decryption Example** - Demonstrates how to encrypt and decrypt text
2. **File Encryption and Decryption Example** - Demonstrates how to encrypt and decrypt files
3. **Wrong Password Demonstration** - Demonstrates the security feature where wrong passwords cannot decrypt

## Security Tips

⚠️ **Important Security Recommendations:**

1. **Avoid Plain Text Password Input** - Not recommended to use `-p` parameter to prevent passwords in command history
2. **Use Strong Passwords** - Recommend at least 12 characters, including uppercase, lowercase, numbers, and symbols
3. **Keep Passwords Safe** - Lost passwords cannot recover encrypted data
4. **Backup Before Encryption** - Backup important files to avoid misoperation risks
5. **Prefer Interactive Mode** - Using interactive input is safer and more reliable

## Technical Details

- Uses `cryptography` library's Fernet implementation (symmetric encryption)
- Uses SHA-256 to derive keys from passwords
- Uses AES-128 encryption algorithm (CBC mode)
- Uses HMAC for message authentication

## FAQ

### Q: What if I forget my password?

A: Unfortunately, if you forget your password, the encrypted data cannot be recovered. This is to ensure data security. Please keep your password safe.

### Q: What is the extension of encrypted files?

A: By default, encrypted files will have `.encrypted` extension added. You can also use the `-o` parameter to customize the output filename.

### Q: Can I encrypt multiple files?

A: The command-line tool processes one file at a time. If you need batch encryption, you can write a Python script calling AnyEncrypt's API.

### Q: Windows shows "anyencrypt is not recognized as an internal or external command"

A: Please ensure:
1. Python is correctly installed and added to PATH
2. pip install completed successfully
3. Reopen the Command Prompt window
4. Try using `python -m anyencrypt` instead of `anyencrypt`

### Q: Mac/Linux shows "command not found"

A: Please try:
1. Use `python3 -m anyencrypt` instead of `anyencrypt`
2. Or add pip installation path to PATH: `export PATH="$HOME/.local/bin:$PATH"`

## License

This demo project uses the MIT License.

AnyEncrypt itself also uses the MIT License, see [AnyEncrypt Project](https://pypi.org/project/anyencrypt/).

## Related Links

- [AnyEncrypt PyPI Page](https://pypi.org/project/anyencrypt/)
- [Python Official Website](https://www.python.org/)
- [Cryptography Library Documentation](https://cryptography.io/)

## Contributing

Issues and Pull Requests are welcome!

---

**Enjoy secure encryption experience!** 🔐
