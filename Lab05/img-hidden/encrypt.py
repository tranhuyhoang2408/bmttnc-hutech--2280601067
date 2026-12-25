import sys
from PIL import Image


def encode_image(image_path, message):
    image = Image.open(image_path).convert("RGB")
    payload = message.encode("utf-8")
    bits = f"{len(payload):032b}" + "".join(f"{byte:08b}" for byte in payload)
    if len(bits) > image.width * image.height * 3:
        raise ValueError("Message is too large for this image")

    pixels = list(image.getdata())
    bit_index = 0
    for index, pixel in enumerate(pixels):
        channels = list(pixel)
        for channel in range(3):
            if bit_index == len(bits):
                break
            channels[channel] = (channels[channel] & ~1) | int(bits[bit_index])
            bit_index += 1
        pixels[index] = tuple(channels)
        if bit_index == len(bits):
            break

    image.putdata(pixels)
    output_path = "encoded_image.png"
    image.save(output_path, format="PNG")
    print("Steganography complete. Encoded image saved as", output_path)


def main():
    if len(sys.argv) != 3:
        print("Usage: python encrypt.py <image_path> <message>")
        return
    encode_image(sys.argv[1], sys.argv[2])


if __name__ == "__main__":
    main()
