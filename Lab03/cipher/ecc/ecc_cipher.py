"""ECDSA signatures using a locally generated NIST P-256 key pair."""

from hashlib import sha256
from pathlib import Path

import ecdsa


class ECCCipher:
    def __init__(self, key_dir=None):
        self.key_dir = Path(key_dir) if key_dir else Path(__file__).parent / "keys"

    def generate_keys(self):
        self.key_dir.mkdir(parents=True, exist_ok=True)
        private_key = ecdsa.SigningKey.generate(curve=ecdsa.NIST256p)
        public_key = private_key.get_verifying_key()
        (self.key_dir / "privateKey.pem").write_bytes(private_key.to_pem())
        (self.key_dir / "publicKey.pem").write_bytes(public_key.to_pem())
        return private_key, public_key

    def load_keys(self):
        private_key = ecdsa.SigningKey.from_pem(
            (self.key_dir / "privateKey.pem").read_bytes()
        )
        public_key = ecdsa.VerifyingKey.from_pem(
            (self.key_dir / "publicKey.pem").read_bytes()
        )
        return private_key, public_key

    @staticmethod
    def sign(message, private_key):
        return private_key.sign_deterministic(message.encode("utf-8"), hashfunc=sha256)

    @staticmethod
    def verify(message, signature, public_key):
        try:
            return public_key.verify(
                signature, message.encode("utf-8"), hashfunc=sha256
            )
        except (ecdsa.BadSignatureError, ValueError):
            return False
