# image_gen.py
"""
Generate a 2D image from x-coordinate IEEE 754 binary data.
Each line is a pixel: 0 = black, 1 = white.
"""
import sys

def read_ieee_lines(filename):
    with open(filename, "r") as f:
        return [line.strip() for line in f if line.strip()]

def extract_mantissa(bits64, include_implicit=True):
    exp_bits = bits64[1:12]
    frac_bits = bits64[12:]
    exp_val = int(exp_bits, 2)
    if include_implicit and exp_val != 0:
        return "1" + frac_bits
    return frac_bits

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 image_gen.py <x-coordinate_ieee.txt> [width]")
        return
    filename = sys.argv[1]
    width = int(sys.argv[2]) if len(sys.argv) > 2 else 32
    x_bins = read_ieee_lines(filename)
    x_mants = [extract_mantissa(b) for b in x_bins]
    # Use most variable bit (e.g., 0)
    pos_x = 0
    pixels = ["⬜" if m[pos_x] == "1" else "⬛" for m in x_mants]
    for i in range(0, len(pixels), width):
        print("".join(pixels[i:i+width]))

if __name__ == "__main__":
    main()
