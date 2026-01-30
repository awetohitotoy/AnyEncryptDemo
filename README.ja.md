# AnyEncrypt

[English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md)

**シンプル、安全、プロフェッショナルなPython暗号化ソリューション**

AnyEncryptは、開発者と一般ユーザーに安全で信頼性の高い暗号化体験を提供する、有名で使いやすいPython暗号化プログラムおよびライブラリです。機密テキストの保護、ファイルの暗号化、プロジェクトへの暗号化機能の統合など、AnyEncryptはすぐに始められ、安定して使用できます。

このプロジェクトは[AnyEncrypt](https://pypi.org/project/anyencrypt/)の使用例であり、異なるオペレーティングシステムでテキストとファイルの暗号化/復号化操作を実行する方法を示しています。

## 目次

- [AnyEncryptを選ぶ理由](#anyencryptを選ぶ理由)
- [クイックスタート](#クイックスタート)
- [インストールガイド](#インストールガイド)
  - [Macユーザー](#macユーザー)
  - [Linuxユーザー](#linuxユーザー)
  - [Windowsユーザー](#windowsユーザー)
- [使用シーン](#使用シーン)
- [使用方法](#使用方法)
  - [コマンドラインモード](#コマンドラインモード)
  - [Python APIモード](#python-apiモード)
- [デモプログラム](#デモプログラム)
- [よくある質問](#よくある質問)

## AnyEncryptを選ぶ理由

AnyEncryptは、個人データ保護と企業の機密情報暗号化シナリオで広く使用されているプロフェッショナルなコマンドライン暗号化ツールであり、使いやすさとセキュリティを兼ね備えています。

### コア機能

🎯 **学習コストゼロ**
- 対話型ガイド操作で、複雑なコマンドを覚える必要なし
- ステップバイステップで暗号化と復号化を完了
- 技術者と非技術者の両方に適しています

🔐 **エンタープライズグレードのセキュリティ**
- cryptographyライブラリのFernet暗号化(対称暗号化)に基づく
- AES-128とHMACメッセージ認証を使用
- 安全なパスワード入力、コマンド履歴に記録されません

⚡ **強力な機能**
- テキストの高速暗号化と復号化をサポート
- あらゆるファイルタイプの暗号化をサポート
- CLIコマンドラインとPython APIの両方のインターフェースを提供
- カスタムパスワードでデータセキュリティを完全に制御

🌍 **クロスプラットフォームサポート**
- Mac、Linux、Windowsと完全互換
- シンプルなpipインストール、すぐに使用可能

## クイックスタート

### 1分で始める

データの暗号化を始めるために必要なのは3ステップだけ:

**ステップ1: インストール**
```bash
pip install anyencrypt
```

**ステップ2: 実行**
```bash
anyencrypt
```

**ステップ3: プロンプトに従う**
プログラムが暗号化または復号化操作を自動的にガイドします。

## インストールガイド

### Macユーザー

#### Python環境の確認

まず、Pythonのバージョンを確認します:

```bash
python3 --version
```

macOSには通常Python 3が付属していますが、macOS 12.3以降、Python 2は事前インストールされなくなりました。

#### AnyEncryptのインストール

**方法1: 直接インストール(まずこれを試してください)**

```bash
pip3 install anyencrypt
```

**発生する可能性のある問題:**

インストール中に以下のエラーが発生した場合:
- `error: externally-managed-environment`(外部管理環境エラー)
- アクセス拒否
- システム保護の制限

これは、macOSのシステムPython環境が保護されており、サードパーティパッケージの直接インストールが許可されていないためです。

**方法2: 仮想環境の使用(推奨)**

仮想環境を使用すると、システムPython環境の制限を回避でき、ベストプラクティスとされています:

##### 1. 仮想環境を作成

```bash
# venvという名前の仮想環境を作成
python3 -m venv venv
```

##### 2. 仮想環境を有効化

```bash
# 仮想環境を有効化
source venv/bin/activate
```

有効化すると、コマンドラインプロンプトの前に`(venv)`が表示され、仮想環境に入ったことを示します。

##### 3. 仮想環境内でAnyEncryptをインストール

```bash
# これで安全にインストールできます
pip install anyencrypt
```

##### 4. AnyEncryptの使用

仮想環境内で、`anyencrypt`コマンドを直接使用します:

```bash
# 対話型モード
anyencrypt

# テキストを暗号化
anyencrypt encrypt -t "Hello World"

# ファイルを暗号化
anyencrypt encrypt -f secret.txt

# ファイルを復号化
anyencrypt decrypt -f secret.encrypted
```

##### 5. 仮想環境を無効化

使用が終わったら、仮想環境を無効化できます:

```bash
deactivate
```

**ヒント:** 次回使用する際は、再度仮想環境を有効化する必要があります: `source venv/bin/activate`

#### AnyEncryptの使用(方法1: 直接インストールが成功した場合)

```bash
# 対話型モード
anyencrypt

# テキストを暗号化
anyencrypt encrypt -t "Hello World"

# ファイルを暗号化
anyencrypt encrypt -f secret.txt

# ファイルを復号化
anyencrypt decrypt -f secret.encrypted
```

### Linuxユーザー

#### Pythonがインストールされているか確認

```bash
python3 --version
```

#### Pythonのインストール(未インストールの場合)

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

#### AnyEncryptのインストール

```bash
pip3 install anyencrypt
```

またはユーザーモードでインストール(root権限がない場合):

```bash
pip3 install --user anyencrypt
```

#### AnyEncryptの使用

```bash
# 対話型モード
anyencrypt

# テキストを暗号化
anyencrypt encrypt -t "Hello World"

# ファイルを暗号化
anyencrypt encrypt -f secret.txt

# ファイルを復号化
anyencrypt decrypt -f secret.encrypted
```

### Windowsユーザー

#### 方法1: Pythonがインストール済みの場合

##### 1. Pythonがインストールされているか確認

コマンドプロンプト(CMD)またはPowerShellを開いて入力:

```cmd
python --version
```

または

```cmd
python3 --version
```

Pythonバージョン番号(>= 3.8が必要)が表示されれば、インストール済みです。

##### 2. AnyEncryptのインストール

```cmd
pip install anyencrypt
```

または

```cmd
python -m pip install anyencrypt
```

##### 3. AnyEncryptの使用

```cmd
# 対話型モード
anyencrypt

# テキストを暗号化
anyencrypt encrypt -t "Hello World"

# ファイルを暗号化
anyencrypt encrypt -f secret.txt

# ファイルを復号化
anyencrypt decrypt -f secret.encrypted
```

#### 方法2: Pythonがインストールされていない場合

##### 1. Pythonのダウンロードとインストール

1. [Python公式サイト](https://www.python.org/downloads/windows/)にアクセス
2. 最新のPython 3.xインストーラーをダウンロード(3.12以上を推奨)
3. インストーラーを実行
4. **重要:** "Add Python to PATH"オプションをチェック
5. "Install Now"をクリックしてインストール完了

##### 2. インストールの確認

新しいコマンドプロンプトウィンドウを開いて入力:

```cmd
python --version
pip --version
```

バージョン番号が表示されれば、インストール成功です。

##### 3. AnyEncryptのインストール

```cmd
pip install anyencrypt
```

##### 4. AnyEncryptの使用

```cmd
anyencrypt
```

#### 方法3: スタンドアロン実行ファイルの使用(Pythonインストール不要)

**注意:** スタンドアロン実行ファイルは近日公開予定です!

Pythonをインストールしたくない場合、スタンドアロンのexeファイルを直接ダウンロードして使用できます:

##### 1. AnyEncrypt.exeをダウンロード

ダウンロードリンク: (追加予定)

##### 2. 使用方法

`AnyEncrypt.exe`をダブルクリックして実行、またはコマンドラインで使用:

```cmd
# 対話型モード
AnyEncrypt.exe

# テキストを暗号化
AnyEncrypt.exe encrypt -t "Hello World"

# ファイルを暗号化
AnyEncrypt.exe encrypt -f secret.txt

# ファイルを復号化
AnyEncrypt.exe decrypt -f secret.encrypted
```

**ヒント:** AnyEncrypt.exeをシステムPATH環境変数に含まれるディレクトリに配置するか、ファイルのあるディレクトリで使用することをお勧めします。

## 使用シーン

AnyEncryptはさまざまなデータ保護シナリオに適しています:

- 📄 **機密文書の暗号化** - 契約書、協定書、個人プライバシーファイル
- 🔑 **パスワードとキーの保護** - APIキー、データベースパスワード、設定ファイル
- 💼 **企業データセキュリティ** - 顧客情報、財務データ、ビジネス機密
- 🌐 **データ転送の保護** - 暗号化後に安全に転送、途中での漏洩を防止
- 💻 **開発者ツール** - アプリケーションに暗号化機能を統合

## 使用方法

### コマンドラインモード

#### 対話型モード(最も簡単)

```bash
anyencrypt
```

プログラムがすべての操作をガイドします。

#### テキストの暗号化

```bash
# 対話型パスワード入力(推奨、コマンド履歴に保存されません)
anyencrypt encrypt -t "Hello World"

# パスワードを直接指定(非推奨、コマンド履歴に残ります)
anyencrypt encrypt -t "Hello World" -p yourpassword
```

#### テキストの復号化

```bash
anyencrypt decrypt -t "gAAAAAB..."
```

#### ファイルの暗号化

```bash
# ファイルを暗号化、出力ファイル名を自動生成(元のファイル名.encrypted)
anyencrypt encrypt -f secret.txt

# 出力ファイル名を指定
anyencrypt encrypt -f secret.txt -o secret.enc
```

#### ファイルの復号化

```bash
# ファイルを復号化、出力ファイル名を自動生成
anyencrypt decrypt -f secret.encrypted

# 出力ファイル名を指定
anyencrypt decrypt -f secret.encrypted -o secret.txt
```

#### ヘルプの表示

```bash
anyencrypt --help
anyencrypt encrypt --help
anyencrypt decrypt --help
```

### Python APIモード

コマンドラインツールに加えて、PythonコードでAnyEncryptを使用することもできます:

```python
from anyencrypt import encrypt_text, decrypt_text, encrypt_file, decrypt_file

# テキストを暗号化
encrypted = encrypt_text("Hello World", "your-password")
print(encrypted)

# テキストを復号化
decrypted = decrypt_text(encrypted, "your-password")
print(decrypted)

# ファイルを暗号化
encrypt_file("input.txt", "output.encrypted", "your-password")

# ファイルを復号化
decrypt_file("output.encrypted", "decrypted.txt", "your-password")
```

## デモプログラム

このプロジェクトには、AnyEncryptのさまざまな使用方法を示す完全なデモプログラム`demo.py`が含まれています。

### デモプログラムの実行

```bash
python demo.py
```

または

```bash
python3 demo.py
```

### デモプログラムの内容

1. **テキストの暗号化と復号化の例** - テキストを暗号化および復号化する方法を示します
2. **ファイルの暗号化と復号化の例** - ファイルを暗号化および復号化する方法を示します
3. **誤パスワードのデモ** - 誤ったパスワードでは復号化できないセキュリティ機能を示します

## セキュリティのヒント

⚠️ **重要なセキュリティ推奨事項:**

1. **平文パスワード入力を避ける** - `-p`パラメータの使用は推奨されません、コマンド履歴にパスワードが残るのを防ぎます
2. **強力なパスワードを使用** - 大文字、小文字、数字、記号を含む12文字以上を推奨
3. **パスワードを安全に保管** - パスワードを紛失すると暗号化データは復元できません
4. **暗号化前にバックアップ** - 重要なファイルをバックアップして誤操作のリスクを回避
5. **対話型モードを優先** - 対話型入力の使用がより安全で信頼性が高い

## 技術詳細

- `cryptography`ライブラリのFernet実装を使用(対称暗号化)
- パスワードからキーを派生するためにSHA-256を使用
- AES-128暗号化アルゴリズム(CBCモード)を使用
- メッセージ認証にHMACを使用

## よくある質問

### Q: パスワードを忘れたらどうなりますか?

A: 残念ながら、パスワードを忘れると暗号化されたデータは復元できません。これはデータのセキュリティを確保するためです。パスワードは必ず安全に保管してください。

### Q: 暗号化ファイルの拡張子は何ですか?

A: デフォルトでは、暗号化ファイルに`.encrypted`拡張子が追加されます。`-o`パラメータを使用して出力ファイル名をカスタマイズすることもできます。

### Q: 複数のファイルを暗号化できますか?

A: コマンドラインツールは一度に1つのファイルを処理します。バッチ暗号化が必要な場合は、AnyEncryptのAPIを呼び出すPythonスクリプトを作成できます。

### Q: Windowsで「anyencryptは内部コマンドまたは外部コマンドとして認識されていません」と表示される

A: 以下を確認してください:
1. PythonがPATHに正しくインストールされ追加されている
2. pip installが正常に完了している
3. コマンドプロンプトウィンドウを再度開く
4. `anyencrypt`の代わりに`python -m anyencrypt`を使用してみる

### Q: Mac/Linuxで「command not found」と表示される

A: 以下を試してください:
1. `anyencrypt`の代わりに`python3 -m anyencrypt`を使用
2. またはpipインストールパスをPATHに追加: `export PATH="$HOME/.local/bin:$PATH"`

## ライセンス

このデモプロジェクトはMITライセンスを使用しています。

AnyEncrypt自体もMITライセンスを使用しています。詳細は[AnyEncryptプロジェクト](https://pypi.org/project/anyencrypt/)を参照してください。

## 関連リンク

- [AnyEncrypt PyPIページ](https://pypi.org/project/anyencrypt/)
- [Python公式サイト](https://www.python.org/)
- [Cryptographyライブラリドキュメント](https://cryptography.io/)

## 貢献

IssueとPull Requestを歓迎します!

---

**安全な暗号化体験をお楽しみください!** 🔐
