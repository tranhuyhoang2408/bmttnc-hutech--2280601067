import sys
from PIL import Image


def decode_image(encoded_image_path):
    image = Image.open(encoded_image_path).convert("RGB")
    bits = (str(channel & 1) for pixel in image.getdata() for channel in pixel)
    length_bits = "".join(next(bits) for _ in range(32))
    length = int(length_bits, 2)
    if length * 8 + 32 > image.width * image.height * 3:
        raise ValueError("No valid hidden message found")
    payload = bytes(int("".join(next(bits) for _ in range(8)), 2) for _ in range(length))
    return payload.decode("utf-8")


def main():
    if len(sys.argv) != 2:
        print("Usage: python decrypt.py <encoded_image_path>")
        return
    print("Decoded message:", decode_image(sys.argv[1]))


if __name__ == "__main__":
    main()
