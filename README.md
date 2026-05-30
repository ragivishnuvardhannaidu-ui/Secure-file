# 🔐 AES Vault — Secure File Encryption System

A professional, **military-grade file encryption web application** built with Flask and AES-256-CBC cryptography. Encrypt any file with industry-standard security and download it immediately—zero server-side storage.

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![Cryptography](https://img.shields.io/badge/AES--256--CBC-EE0000?style=flat-square)
![Security](https://img.shields.io/badge/HMAC--Verified-00AA00?style=flat-square)

**[Features](#-features) • [Installation](#-setup--installation) • [Usage](#-how-to-use) • [Architecture](#-technical-architecture) • [Security](#-security-notes)**

</div>

---

## ✨ Features

- **🔒 AES-256-CBC Encryption** — Industry-standard symmetric encryption (NIST-approved)
- **🔑 PBKDF2 Key Derivation** — 200,000 SHA-256 iterations with random 128-bit salt
- **✅ HMAC Integrity Check** — SHA-256 HMAC detects tampering or wrong passwords instantly
- **🎲 Random IV + Salt** — Every encryption is unique; same file + same password = different ciphertext (semantic security)
- **💪 Password Strength Meter** — Real-time feedback on password quality
- **✨ Dark Cyberpunk UI** — Beautiful, modern interface with drag-and-drop support
- **🚫 Zero File Storage** — Files are processed in-memory and never persisted on the server

---

## 🛠️ Setup & Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser

### Quick Start

**1. Clone the Repository**
```bash
git clone https://github.com/ragivishnuvardhannaidu-ui/Secure-file.git
cd Secure-file/aes_vault
```

**2. Install Dependencies**
```bash
pip install -r requirements.txt
```

**3. Run the Application**
```bash
python app.py
```

**4. Open in Browser**
```
http://localhost:5000
```

You should see the AES Vault interface ready for encryption/decryption.

---

## 🔒 How to Use

### Encrypt a File

1. Open the application and click the **ENCRYPT** tab
2. Drag & drop or browse to select any file (supports files up to 50MB)
3. Enter a strong password (minimum 6 characters recommended)
4. Review the password strength meter
5. Click **⚡ ENCRYPT & DOWNLOAD**
6. Your encrypted `.vault` file will be downloaded automatically

### Decrypt a File

1. Click the **DECRYPT** tab
2. Select the `.vault` file you want to decrypt
3. Enter the same password used for encryption
4. Click **🔓 DECRYPT & DOWNLOAD**
5. The original file is restored and downloaded

> ⚠️ **Important:** Keep your password safe. If lost, there is **no recovery mechanism**—the file cannot be decrypted without the exact password.

---

## 🏗️ Technical Architecture

### System Overview

```
┌─────────────┐     HTTP POST      ┌─────────────────────────┐
│  Browser    │ ──────────────────► │  Flask Backend          │
│  (UI)       │ ◄────────────────── │                         │
│             │   Encrypted File   │  AES-256-CBC             │
└─────────────┘                    │  PBKDF2 + SHA-256        │
                                    │  HMAC Integrity          │
                                    └─────────────────────────┘
```

### Encrypted File Format (.vault)

```
[MAGIC(6)] [SALT(16)] [IV(16)] [HMAC(32)] [CIPHERTEXT(N)]
```

| Field       | Size     | Description                                      |
|-------------|----------|--------------------------------------------------|
| **MAGIC**   | 6 bytes  | File identifier: `VAULT1` (prevents format confusion) |
| **SALT**    | 16 bytes | Random salt for PBKDF2 key derivation           |
| **IV**      | 16 bytes | Random initialization vector for AES            |
| **HMAC**    | 32 bytes | SHA-256 HMAC for integrity verification         |
| **CIPHERTEXT** | N bytes | AES-256-CBC encrypted file data                |

### Cryptographic Flow

```
User Password → PBKDF2 (200k iterations) → Derived Key (256-bit)
                                              ↓
                                        AES-256-CBC Encryption
                                              ↓
                        [IV][SALT][HMAC][Ciphertext] → .vault file
```

---

## 🔐 Security Features Breakdown

### 1. **AES-256-CBC Encryption**
- **Algorithm:** Advanced Encryption Standard with 256-bit keys
- **Mode:** Cipher Block Chaining (CBC) for semantic security
- **Block Size:** 128 bits
- **Strength:** Military-grade (equivalent to NSA Suite B recommendations)

### 2. **PBKDF2 Key Derivation**
- **Hash Function:** SHA-256
- **Iterations:** 200,000 (recommended by OWASP as of 2024)
- **Salt:** 128-bit random value per encryption
- **Purpose:** Prevents rainbow table attacks and password cracking

### 3. **HMAC Integrity Verification**
- **Algorithm:** HMAC-SHA-256
- **Purpose:** Detects tampering, corruption, or wrong password attempts
- **Verification Timing:** Before decryption attempt
- **Security:** Prevents padding oracle attacks

### 4. **Semantic Security**
- **Random IV:** Each encryption generates a new IV
- **Random Salt:** Each encryption uses a new salt for PBKDF2
- **Result:** Same plaintext + same password → different ciphertext every time
- **Benefit:** Cannot link encrypted files to each other

---

## 📁 Project Structure

```
Secure-file/
├── aes_vault/
│   ├── app.py                # Flask application & AES-256-CBC logic
│   ├── requirements.txt       # Python dependencies
│   ├── README.md             # This file
│   └── templates/
│       └── index.html        # Frontend UI with password strength meter
├── .gitignore
└── LICENSE
```

---

## 📦 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| **Flask** | ^2.0 | Web framework for serving the encryption application |
| **pycryptodome** | ^3.15+ | AES encryption, PBKDF2, secure random number generation |

Install all dependencies:
```bash
pip install -r requirements.txt
```

---

## 🔐 Security Notes & Best Practices

### Password Security
- ✅ Use a **strong, unique password** — the encryption strength depends entirely on password entropy
- ✅ Passwords should be at least 12 characters with mixed case, numbers, and symbols
- ✅ Avoid dictionary words or predictable patterns
- ❌ Never reuse passwords across applications

### File Safety
- ✅ Keep your password safe — there is **NO recovery mechanism**
- ✅ Encrypted files cannot be decrypted without the exact password
- ✅ Store encrypted files securely (encrypted cloud storage recommended)
- ✅ Test decryption before deleting the original file

### Server Security
- ✅ The server **never stores files or passwords**
- ✅ All processing is done in-memory and wiped after completion
- ✅ HTTPS should be used in production (implement with reverse proxy)
- ✅ Consider rate limiting on production deployments

### Compliance
- ✅ AES-256-CBC is NIST-approved for classified information
- ✅ Suitable for GDPR, HIPAA, and other compliance requirements
- ✅ No key escrow or backdoors

---

## ⚠️ Disclaimer

This application is designed for **educational and legitimate personal use**. Users are solely responsible for:
- Ensuring compliance with applicable data protection and encryption laws
- Safeguarding their passwords
- Understanding the security model and limitations
- Compliance with local and international encryption regulations

**Use responsibly and legally.** 🚀

---

## 🚀 Roadmap

- [ ] Add multi-file encryption (batch processing)
- [ ] Implement RSA-2048 envelope encryption for key distribution
- [ ] Add file shredding (secure deletion)
- [ ] Support for password-protected archives
- [ ] Web Worker implementation for client-side encryption
- [ ] API endpoint for programmatic encryption

---

## 📄 License

This project is open source. See LICENSE file for details.

---

**Built with 🔐 by Ragi Vishnu Vardhan Naidu**

*Questions or issues? Open a GitHub issue or contact me directly.*
