# vault.py - Save/load encrypted cookie vault

import json
from datetime import datetime
import socket

from crypto.encrypt import encrypt_data, decrypt_data

def save_vault(cookies, output_file, passphrase):
    vault = {
        "hostname": socket.gethostname(),
        "timestamp": datetime.utcnow().isoformat(),
        "cookies": cookies,
    }

    blob = json.dumps(vault, indent=2).encode()
    encrypted = encrypt_data(blob, passphrase)

    with open(output_file, 'wb') as f:
        f.write(encrypted)

    print(f"[+] Encrypted cookie vault saved to: {output_file}")

def load_vault(vault_file, passphrase):
    with open(vault_file, 'rb') as f:
        encrypted = f.read()

    decrypted = decrypt_data(encrypted, passphrase)
    return json.loads(decrypted.decode())