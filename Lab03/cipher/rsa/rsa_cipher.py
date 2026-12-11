"""RSA encryption and signatures using a locally generated key pair."""

from pathlib import Path

import rsa


class RSACipher:
    def __init__(self, key_dir=None):
        self.key_dir = Path(key_dir) if key_dir else Path(__file__).parent / "keys"

    def generate_keys(self):
        self.key_dir.mkdir(parents=True, exist_ok=True)
        public_key, private_key = rsa.newkeys(2048)
        (self.key_dir / "publicKey.pem").write_bytes(public_key.save_pkcs1())
        (self.key_dir / "privateKey.pem").write_bytes(private_key.save_pkcs1())
        return private_key, public_key

    def load_keys(self):
        private_key = rsa.PrivateKey.load_pkcs1(
            (self.key_dir / "privateKey.pem").read_bytes()
        )
        public_key = rsa.PublicKey.load_pkcs1(
            (self.key_dir / "publicKey.pem").read_bytes()
        )
        return private_key, public_key

    @staticmethod
    def encrypt(message, public_key):
        return rsa.encrypt(message.encode("utf-8"), public_key)

    @staticmethod
    def decrypt(ciphertext, private_key):
        return rsa.decrypt(ciphertext, private_key).decode("utf-8")

    @staticmethod
    def sign(message, private_key):
        return rsa.sign(message.encode("utf-8"), private_key, "SHA-256")

    @staticmethod
    def verify(message, signature, public_key):
        try:
            rsa.verify(message.encode("utf-8"), signature, public_key)
            return True
        except rsa.VerificationError:
            return False
