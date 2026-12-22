import sys
from PIL import Image

def decode_image(encoded_image_path):
    img = Image.open(encoded_image_path).convert('RGB')
    width, height = img.size
    binary_message = ""

    for row in range(height):
        for col in range(width):
            pixel = img.getpixel((col, row))

            for color_channel in range(3):
                binary_message += format(pixel[color_channel], '08b')[-1]

    message = ""
    for i in range(0, len(binary_message), 8):
        if binary_message[i:i+16] == '1111111111111110':  # Dấu kết thúc
            return message
        message += chr(int(binary_message[i:i+8], 2))

    return "(Không tìm thấy thông điệp)"

def main():
    if len(sys.argv) != 2:
        print("Usage: python decrypt.py <encoded_image_path>")
        return

    print("Decoded message:", decode_image(sys.argv[1]))

if __name__ == "__main__":
    main()
