"""Local API used by the RSA and ECC desktop exercises."""

from flask import Flask, jsonify, request
import rsa

from cipher.rsa import RSACipher
from cipher.ecc import ECCCipher


app = Flask(__name__)
rsa_cipher = RSACipher()
ecc_cipher = ECCCipher()


def payload():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    return data


@app.errorhandler(ValueError)
def bad_request(error):
    return jsonify({"error": str(error)}), 400


@app.errorhandler(FileNotFoundError)
def missing_keys(error):
    return jsonify({"error": "Generate keys first"}), 409


@app.get("/api/rsa/generate_keys")
def rsa_generate_keys():
    rsa_cipher.generate_keys()
    return jsonify({"message": "Keys generated successfully"})


@app.post("/api/rsa/encrypt")
def rsa_encrypt():
    data = payload()
    if data.get("key_type", "public") != "public":
        raise ValueError("Use the public key for encryption")
    _, public_key = rsa_cipher.load_keys()
    encrypted = rsa_cipher.encrypt(data["message"], public_key)
    return jsonify({"encrypted_message": encrypted.hex()})


@app.post("/api/rsa/decrypt")
def rsa_decrypt():
    data = payload()
    if data.get("key_type", "private") != "private":
        raise ValueError("Use the private key for decryption")
    private_key, _ = rsa_cipher.load_keys()
    try:
        decrypted = rsa_cipher.decrypt(bytes.fromhex(data["ciphertext"]), private_key)
    except (ValueError, OverflowError, UnicodeDecodeError, rsa.DecryptionError) as error:
        raise ValueError("Invalid ciphertext") from error
    return jsonify({"decrypted_message": decrypted})


@app.post("/api/rsa/sign")
def rsa_sign():
    private_key, _ = rsa_cipher.load_keys()
    signature = rsa_cipher.sign(payload()["message"], private_key)
    return jsonify({"signature": signature.hex()})


@app.post("/api/rsa/verify")
def rsa_verify():
    data = payload()
    try:
        signature = bytes.fromhex(data["signature"])
    except ValueError:
        return jsonify({"is_verified": False})
    _, public_key = rsa_cipher.load_keys()
    return jsonify({"is_verified": rsa_cipher.verify(
        data["message"], signature, public_key
    )})


@app.get("/api/ecc/generate_keys")
def ecc_generate_keys():
    ecc_cipher.generate_keys()
    return jsonify({"message": "Keys generated successfully"})


@app.post("/api/ecc/sign")
def ecc_sign():
    private_key, _ = ecc_cipher.load_keys()
    signature = ecc_cipher.sign(payload()["message"], private_key)
    return jsonify({"signature": signature.hex()})


@app.post("/api/ecc/verify")
def ecc_verify():
    data = payload()
    try:
        signature = bytes.fromhex(data["signature"])
    except ValueError:
        return jsonify({"is_verified": False})
    _, public_key = ecc_cipher.load_keys()
    return jsonify({"is_verified": ecc_cipher.verify(
        data["message"], signature, public_key
    )})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
