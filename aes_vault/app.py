from flask import Flask, render_template, request, send_file, jsonify
from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Hash import SHA256
from Crypto.Random import get_random_bytes
import os
import io
import zipfile
import base64
import hashlib

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max

SALT_SIZE = 16
KEY_SIZE = 32  # AES-256
IV_SIZE = 16
ITERATIONS = 200000
MAGIC = b'VAULT1'


def derive_key(password: str, salt: bytes) -> bytes:
    return PBKDF2(
        password.encode('utf-8'),
        salt,
        dkLen=KEY_SIZE,
        count=ITERATIONS,
        prf=lambda p, s: __import__('hmac').new(p, s, __import__('hashlib').sha256).digest()
    )


def encrypt_data(data: bytes, password: str) -> bytes:
    salt = get_random_bytes(SALT_SIZE)
    key = derive_key(password, salt)
    iv = get_random_bytes(IV_SIZE)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    # Pad data to AES block size (16 bytes)
    pad_len = 16 - (len(data) % 16)
    data += bytes([pad_len] * pad_len)
    encrypted = cipher.encrypt(data)
    # Compute HMAC for integrity
    mac = hashlib.sha256(salt + iv + encrypted).digest()
    return MAGIC + salt + iv + mac + encrypted


def decrypt_data(data: bytes, password: str) -> bytes:
    if not data.startswith(MAGIC):
        raise ValueError("Invalid file format or corrupted data.")
    offset = len(MAGIC)
    salt = data[offset:offset + SALT_SIZE]
    offset += SALT_SIZE
    iv = data[offset:offset + IV_SIZE]
    offset += IV_SIZE
    mac = data[offset:offset + 32]
    offset += 32
    encrypted = data[offset:]
    # Verify integrity
    expected_mac = hashlib.sha256(salt + iv + encrypted).digest()
    if mac != expected_mac:
        raise ValueError("Integrity check failed. Wrong password or tampered file.")
    key = derive_key(password, salt)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted = cipher.decrypt(encrypted)
    # Remove padding
    pad_len = decrypted[-1]
    if pad_len < 1 or pad_len > 16:
        raise ValueError("Wrong password or corrupted file.")
    return decrypted[:-pad_len]


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/encrypt', methods=['POST'])
def encrypt_file():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded.'}), 400
        file = request.files['file']
        password = request.form.get('password', '')
        if not password:
            return jsonify({'error': 'Password is required.'}), 400
        if len(password) < 6:
            return jsonify({'error': 'Password must be at least 6 characters.'}), 400
        if file.filename == '':
            return jsonify({'error': 'No file selected.'}), 400

        data = file.read()
        encrypted = encrypt_data(data, password)

        output = io.BytesIO(encrypted)
        output.seek(0)
        encrypted_filename = file.filename + '.vault'
        return send_file(
            output,
            as_attachment=True,
            download_name=encrypted_filename,
            mimetype='application/octet-stream'
        )
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/decrypt', methods=['POST'])
def decrypt_file():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded.'}), 400
        file = request.files['file']
        password = request.form.get('password', '')
        if not password:
            return jsonify({'error': 'Password is required.'}), 400
        if file.filename == '':
            return jsonify({'error': 'No file selected.'}), 400

        data = file.read()
        decrypted = decrypt_data(data, password)

        # Strip .vault extension if present
        original_name = file.filename
        if original_name.endswith('.vault'):
            original_name = original_name[:-6]

        output = io.BytesIO(decrypted)
        output.seek(0)
        return send_file(
            output,
            as_attachment=True,
            download_name=original_name,
            mimetype='application/octet-stream'
        )
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/analyze', methods=['POST'])
def analyze_file():
    """Returns basic file info without uploading."""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file.'}), 400
        file = request.files['file']
        data = file.read()
        size = len(data)
        ext = os.path.splitext(file.filename)[1].lower()
        is_vault = data.startswith(MAGIC)
        return jsonify({
            'filename': file.filename,
            'size': size,
            'size_human': _human_size(size),
            'extension': ext,
            'is_vault': is_vault
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


def _human_size(n):
    for unit in ['B', 'KB', 'MB', 'GB']:
        if n < 1024:
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} TB"


if __name__ == '__main__':
    app.run(debug=True, port=5000)
