"""Desktop client for the Caesar API from Lab 2."""

import sys

import requests
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox

from ui.caesar import Ui_MainWindow


API_ROOT = "http://127.0.0.1:5000/api/caesar"


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)

    def _request(self, operation, payload, response_key, target):
        try:
            response = requests.post(
                f"{API_ROOT}/{operation}", json=payload, timeout=5
            )
            response.raise_for_status()
            target.setPlainText(response.json()[response_key])
        except (requests.RequestException, KeyError, ValueError) as exc:
            QMessageBox.warning(self, "API error", str(exc))

    def call_api_encrypt(self):
        self._request(
            "encrypt",
            {"plain_text": self.ui.txt_plain_text.toPlainText(),
             "key": self.ui.txt_key.text()},
            "encrypted_message",
            self.ui.txt_cipher_text,
        )

    def call_api_decrypt(self):
        self._request(
            "decrypt",
            {"cipher_text": self.ui.txt_cipher_text.toPlainText(),
             "key": self.ui.txt_key.text()},
            "decrypted_message",
            self.ui.txt_plain_text,
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
