# 🔐 AES Vault — Secure File Encryption System

A professional, military-grade file encryption web application built with Flask and AES-256-CBC.

---

## ✨ Features

- **AES-256-CBC Encryption** — Industry-standard symmetric encryption
- **PBKDF2 Key Derivation** — 200,000 SHA-256 iterations with random 128-bit salt
- **HMAC Integrity Check** — SHA-256 HMAC detects tampering or wrong passwords instantly
- **Random IV + Salt** — Every encryption is unique; same file + same password = different ciphertext
- **Password Strength Meter** — Real-time feedback on password quality
- **Drag & Drop Interface** — Beautiful dark cyberpunk UI
- **No File Storage** — Files are processed in-memory and never saved on the server

---

## 🛠️ Setup & Installation

### 1. Prerequisites
- Python 3.8+
- pip

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the App

```bash
python app.py
```

### 4. Open in Browser

```
http://localhost:5000
```

---

## 🔒 How to Use

### Encrypt a File
1. Click **ENCRYPT** tab
2. Drag & drop or browse to select any file (up to 50MB)
3. Enter a strong password (minimum 6 characters)
4. Click **⚡ ENCRYPT & DOWNLOAD**
5. Your encrypted `.vault` file will be downloaded automatically

### Decrypt a File
1. Click **DECRYPT** tab
2. Select the `.vault` file
3. Enter the same password used for encryption
4. Click **🔓 DECRYPT & DOWNLOAD**
5. The original file is restored and downloaded

---

## 🏗️ Technical Architecture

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

| Field      | Size    | Description                        |
|------------|---------|------------------------------------|
| MAGIC      | 6 bytes | File identifier: `VAULT1`          |
| SALT       | 16 bytes| Random salt for PBKDF2             |
| IV         | 16 bytes| Random initialization vector       |
| HMAC       | 32 bytes| SHA-256 integrity check            |
| CIPHERTEXT | N bytes | AES-256-CBC encrypted data         |

---

## 🔐 Security Notes

- Use a **strong, unique password** — the encryption strength depends on it
- Keep your password safe — there is **no recovery** mechanism
- Encrypted files cannot be decrypted without the exact password
- The server never stores files or passwords; all processing is in-memory

---

## 📁 Project Structure

```
aes_vault/
├── app.py              # Flask application & AES logic
├── requirements.txt    # Python dependencies
├── README.md           # This file
└── templates/
    └── index.html      # Frontend UI
```

---

## 📦 Dependencies

| Package        | Purpose                         |
|----------------|---------------------------------|
| Flask          | Web framework                   |
| pycryptodome   | AES encryption, PBKDF2, RNG     |

---

## ⚠️ Disclaimer

This application is for educational and legitimate personal use. Always comply with applicable laws when encrypting files.
