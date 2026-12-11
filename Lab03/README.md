# Lab 3: Ứng dụng bảo mật PyQt5

Cài đặt thư viện tại thư mục `Lab03`:

```powershell
pip install -r requirements.txt
```

Chạy API RSA và ECC trong một terminal:

```powershell
python api.py
```

Chạy một ứng dụng desktop trong terminal khác:

```powershell
python rsa_cipher.py
python ecc_cipher.py
```

Ứng dụng Caesar sử dụng API của Lab 2. Chạy `python api.py` trong thư mục
`Lab02`, sau đó chạy `python caesar_cipher.py` trong `Lab03`.

Các cặp khóa RSA/ECC được tạo khi bấm **Generate Keys** và lưu trong
`cipher/rsa/keys` hoặc `cipher/ecc/keys`. Các file `.pem` không được commit.
File `.ui` có thể mở bằng Qt Designer; chạy `python ui/generate.py caesar rsa ecc`
để tạo lại file Python từ giao diện.
