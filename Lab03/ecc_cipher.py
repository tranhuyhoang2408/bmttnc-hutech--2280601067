"""Desktop client for the ECC signature exercise."""

import sys

import requests
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox

from ui.ecc import Ui_MainWindow


API_ROOT = "http://127.0.0.1:5000/api/ecc"


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_gen_keys.clicked.connect(self.call_api_gen_keys)
        self.ui.btn_sign.clicked.connect(self.call_api_sign)
        self.ui.btn_verify.clicked.connect(self.call_api_verify)

    def _request(self, method, endpoint, data=None):
        try:
            response = requests.request(
                method, f"{API_ROOT}/{endpoint}", json=data, timeout=10
            )
            response.raise_for_status()
            return response.json()
        except (requests.RequestException, ValueError) as exc:
            QMessageBox.warning(self, "API error", str(exc))
            return None

    def call_api_gen_keys(self):
        result = self._request("GET", "generate_keys")
        if result:
            QMessageBox.information(self, "ECC", result["message"])

    def call_api_sign(self):
        result = self._request("POST", "sign", {
            "message": self.ui.txt_info.toPlainText()
        })
        if result:
            self.ui.txt_sign.setPlainText(result["signature"])

    def call_api_verify(self):
        result = self._request("POST", "verify", {
            "message": self.ui.txt_info.toPlainText(),
            "signature": self.ui.txt_sign.toPlainText(),
        })
        if result is not None:
            text = "Verified successfully" if result["is_verified"] else "Verification failed"
            QMessageBox.information(self, "ECC", text)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
