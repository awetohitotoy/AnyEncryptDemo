# AnyEncrypt

[English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md)

**简单、安全、专业的 Python 加密解决方案**

AnyEncrypt 是一款知名、简单好用的 Python 加密程序和库,为开发者和普通用户提供安全可靠的加密体验。无论是保护敏感文本、加密文件,还是在项目中集成加密能力,AnyEncrypt 都能快速上手、稳定可用。

本项目是 [AnyEncrypt](https://pypi.org/project/anyencrypt/) 的使用示例,展示如何在不同操作系统上进行文本和文件的加密解密操作。

## 目录

- [为什么选择 AnyEncrypt?](#为什么选择-anyencrypt)
- [快速开始](#快速开始)
- [安装指南](#安装指南)
  - [Mac 用户](#mac-用户)
  - [Linux 用户](#linux-用户)
  - [Windows 用户](#windows-用户)
- [应用场景](#应用场景)
- [使用方法](#使用方法)
  - [命令行模式](#命令行模式)
  - [Python API 模式](#python-api-模式)
- [示例程序](#示例程序)
- [常见问题](#常见问题)

## 为什么选择 AnyEncrypt?

AnyEncrypt 是一款专业的命令行加密工具,已被广泛应用于个人数据保护和企业敏感信息加密场景,兼具易用性与安全性。

### 核心特性

🎯 **零学习成本**
- 交互式引导操作,无需记忆复杂命令
- 友好的中文提示,一步步完成加密解密
- 适合技术和非技术用户

🔐 **企业级安全**
- 基于 cryptography 库的 Fernet 加密（对称加密）
- 使用 AES-128 和 HMAC 消息认证
- 密码安全输入,不留命令历史记录

⚡ **功能强大**
- 支持文本快速加密解密
- 支持任意类型文件加密
- 提供 CLI 命令行和 Python API 双接口
- 自定义密码,完全掌控数据安全

🌍 **跨平台支持**
- Mac、Linux、Windows 全平台兼容
- 简单的 pip 安装,开箱即用

## 快速开始

### 一分钟上手

只需三步,即可开始加密您的数据：

**步骤 1：安装**
```bash
pip install anyencrypt
```

**步骤 2：运行**
```bash
anyencrypt
```

**步骤 3：按提示操作**
程序会自动引导您完成加密或解密操作。

## 安装指南

### Mac 用户

#### 检查 Python 环境

首先检查 Python 版本：

```bash
python3 --version
```

macOS 通常自带 Python 3，但从 macOS 12.3 开始，系统不再预装 Python 2。

#### 安装 AnyEncrypt

**方式一：直接安装（推荐优先尝试）**

```bash
pip3 install anyencrypt
```

**可能遇到的问题：**

如果安装时遇到以下错误：
- `error: externally-managed-environment` (外部管理的环境错误)
- 权限被拒绝
- 系统保护限制

这是因为 macOS 系统自带的 Python 环境受到保护，不允许直接安装第三方包。

**方式二：使用虚拟环境（推荐）**

虚拟环境可以避免系统 Python 环境的限制，这是最佳实践：

##### 1. 创建虚拟环境

```bash
# 创建名为 venv 的虚拟环境
python3 -m venv venv
```

##### 2. 激活虚拟环境

```bash
# 激活虚拟环境
source venv/bin/activate
```

激活后，命令行提示符前会显示 `(venv)`，表示已进入虚拟环境。

##### 3. 在虚拟环境中安装 AnyEncrypt

```bash
# 现在可以安全地安装了
pip install anyencrypt
```

##### 4. 使用 AnyEncrypt

在虚拟环境中，直接使用 `anyencrypt` 命令：

```bash
# 交互式模式
anyencrypt

# 加密文本
anyencrypt encrypt -t "Hello World"

# 加密文件
anyencrypt encrypt -f secret.txt

# 解密文件
anyencrypt decrypt -f secret.encrypted
```

##### 5. 退出虚拟环境

使用完毕后，可以退出虚拟环境：

```bash
deactivate
```

**提示：** 下次使用时，需要再次激活虚拟环境：`source venv/bin/activate`

#### 使用 AnyEncrypt（方式一：直接安装成功的情况）

```bash
# 交互式模式
anyencrypt

# 加密文本
anyencrypt encrypt -t "Hello World"

# 加密文件
anyencrypt encrypt -f secret.txt

# 解密文件
anyencrypt decrypt -f secret.encrypted
```

### Linux 用户

#### 检查 Python 是否已安装

```bash
python3 --version
```

#### 安装 Python（如果未安装）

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

#### 安装 AnyEncrypt

```bash
pip3 install anyencrypt
```

或者使用用户模式安装（如果没有 root 权限）：

```bash
pip3 install --user anyencrypt
```

#### 使用 AnyEncrypt

```bash
# 交互式模式
anyencrypt

# 加密文本
anyencrypt encrypt -t "Hello World"

# 加密文件
anyencrypt encrypt -f secret.txt

# 解密文件
anyencrypt decrypt -f secret.encrypted
```

### Windows 用户

#### 方式一：已安装 Python

##### 1. 检查 Python 是否已安装

打开命令提示符（CMD）或 PowerShell,输入：

```cmd
python --version
```

或

```cmd
python3 --version
```

如果显示 Python 版本号（需要 >= 3.8）,说明已安装。

##### 2. 安装 AnyEncrypt

```cmd
pip install anyencrypt
```

或

```cmd
python -m pip install anyencrypt
```

##### 3. 使用 AnyEncrypt

```cmd
# 交互式模式
anyencrypt

# 加密文本
anyencrypt encrypt -t "Hello World"

# 加密文件
anyencrypt encrypt -f secret.txt

# 解密文件
anyencrypt decrypt -f secret.encrypted
```

#### 方式二：未安装 Python

##### 1. 下载并安装 Python

1. 访问 [Python 官网](https://www.python.org/downloads/windows/)
2. 下载最新的 Python 3.x 安装程序（建议下载 3.12 或更高版本）
3. 运行安装程序
4. **重要：** 勾选 "Add Python to PATH" 选项
5. 点击 "Install Now" 完成安装

##### 2. 验证安装

打开新的命令提示符窗口,输入：

```cmd
python --version
pip --version
```

如果显示版本号,说明安装成功。

##### 3. 安装 AnyEncrypt

```cmd
pip install anyencrypt
```

##### 4. 使用 AnyEncrypt

```cmd
anyencrypt
```

#### 方式三：使用独立可执行文件（无需安装 Python）

**注意：** 独立可执行文件即将发布,敬请期待！

如果你不想安装 Python,可以直接下载独立的 exe 文件使用：

##### 1. 下载 AnyEncrypt.exe

下载地址：（待添加）

##### 2. 使用方法

双击 `AnyEncrypt.exe` 运行,或在命令行中使用：

```cmd
# 交互式模式
AnyEncrypt.exe

# 加密文本
AnyEncrypt.exe encrypt -t "Hello World"

# 加密文件
AnyEncrypt.exe encrypt -f secret.txt

# 解密文件
AnyEncrypt.exe decrypt -f secret.encrypted
```

**提示：** 建议将 AnyEncrypt.exe 放在系统 PATH 环境变量包含的目录中,或者在文件所在目录使用。

## 应用场景

AnyEncrypt 适用于多种数据保护场景：

- 📄 **敏感文档加密** - 合同、协议、个人隐私文件
- 🔑 **密码和密钥保护** - API 密钥、数据库密码、配置文件
- 💼 **企业数据安全** - 客户信息、财务数据、商业机密
- 🌐 **数据传输保护** - 加密后安全传输,防止中途泄露
- 💻 **开发者工具** - 在应用中集成加密功能

## 使用方法

### 命令行模式

#### 交互式模式（最简单）

```bash
anyencrypt
```

程序会引导你完成所有操作。

#### 加密文本

```bash
# 交互式输入密码（推荐,不会保存在命令历史中）
anyencrypt encrypt -t "Hello World"

# 直接指定密码（不推荐,会在命令历史中留下记录）
anyencrypt encrypt -t "Hello World" -p yourpassword
```

#### 解密文本

```bash
anyencrypt decrypt -t "gAAAAAB..."
```

#### 加密文件

```bash
# 加密文件,自动生成输出文件名（原文件名.encrypted）
anyencrypt encrypt -f secret.txt

# 指定输出文件名
anyencrypt encrypt -f secret.txt -o secret.enc
```

#### 解密文件

```bash
# 解密文件,自动生成输出文件名
anyencrypt decrypt -f secret.encrypted

# 指定输出文件名
anyencrypt decrypt -f secret.encrypted -o secret.txt
```

#### 查看帮助

```bash
anyencrypt --help
anyencrypt encrypt --help
anyencrypt decrypt --help
```

### Python API 模式

除了命令行工具,你也可以在 Python 代码中使用 AnyEncrypt：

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

## 示例程序

本项目包含一个完整的示例程序 `demo.py`,演示了 AnyEncrypt 的各种使用方法。

### 运行示例程序

```bash
python demo.py
```

或

```bash
python3 demo.py
```

### 示例程序包含的内容

1. **文本加密和解密示例** - 演示如何加密和解密文本
2. **文件加密和解密示例** - 演示如何加密和解密文件
3. **错误密码演示** - 演示使用错误密码无法解密的安全特性

## 安全提示

⚠️ **重要安全建议：**

1. **避免明文输入密码** - 不建议使用 `-p` 参数,防止密码留在命令历史
2. **使用强密码** - 建议至少 12 位,包含大小写、数字和符号
3. **妥善保管密码** - 密码遗失将无法恢复加密数据
4. **加密前备份** - 对重要文件进行备份,避免误操作风险
5. **优先交互式模式** - 使用交互式输入更安全可靠

## 技术细节

- 使用 `cryptography` 库的 Fernet 实现（对称加密）
- 使用 SHA-256 从密码派生密钥
- 使用 AES-128 加密算法（CBC 模式）
- 使用 HMAC 进行消息认证

## 常见问题

### Q: 忘记密码怎么办?

A: 很遗憾,如果忘记密码,加密的数据将无法恢复。这是为了保证数据的安全性。请务必妥善保管密码。

### Q: 加密文件的扩展名是什么?

A: 默认情况下,加密文件会添加 `.encrypted` 扩展名。你也可以使用 `-o` 参数自定义输出文件名。

### Q: 可以加密多个文件吗?

A: 命令行工具每次处理一个文件。如果需要批量加密,可以编写 Python 脚本调用 AnyEncrypt 的 API。

### Q: Windows 上提示 "anyencrypt 不是内部或外部命令"

A: 请确保：
1. Python 已正确安装并添加到 PATH
2. pip install 成功完成
3. 重新打开命令提示符窗口
4. 尝试使用 `python -m anyencrypt` 代替 `anyencrypt`

### Q: Mac/Linux 上提示 "command not found"

A: 请尝试：
1. 使用 `python3 -m anyencrypt` 代替 `anyencrypt`
2. 或者将 pip 安装路径添加到 PATH：`export PATH="$HOME/.local/bin:$PATH"`

## 许可证

本示例项目采用 MIT 许可证。

AnyEncrypt 本身也采用 MIT 许可证,详见 [AnyEncrypt 项目](https://pypi.org/project/anyencrypt/)。

## 相关链接

- [AnyEncrypt PyPI 页面](https://pypi.org/project/anyencrypt/)
- [Python 官网](https://www.python.org/)
- [Cryptography 库文档](https://cryptography.io/)

## 贡献

欢迎提交 Issue 和 Pull Request！

---

**享受安全的加密体验！** 🔐
