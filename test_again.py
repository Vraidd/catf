import struct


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


def extract_bitstream_xy(x_mants, y_mants, pos_x, pos_y):
    bits = []
    for xm, ym in zip(x_mants, y_mants):
        bits.append(xm[pos_x])
        bits.append(ym[pos_y])
    return "".join(bits)


def bits_to_bytes(bitstream):
    pad = (-len(bitstream)) % 8
    bitstream += "0" * pad
    return bytes(int(bitstream[i : i + 8], 2) for i in range(0, len(bitstream), 8))


def try_decode(data_bytes):
    print("Direct ASCII:", data_bytes.decode("ascii", errors="replace"))
    for key in range(256):
        xored = bytes(b ^ key for b in data_bytes)
        if all(32 <= c < 127 for c in xored):
            print(f"XOR 0x{key:02x}:", xored.decode("ascii"))


if __name__ == "__main__":
    # Load IEEE binaries
    x_bins = read_ieee_lines("x-coordinate_ieee.txt")
    y_bins = read_ieee_lines("y-coordinate_ieee.txt")

    # Extract mantissas
    x_mants = [extract_mantissa(b) for b in x_bins]
    y_mants = [extract_mantissa(b) for b in y_bins]

    # Use top variable bit positions
    pos_x = 1
    pos_y = 1

    # Show color for each x and y bit per line
    for xm, ym in zip(x_mants, y_mants):
        x_bit = xm[pos_x]
        y_bit = ym[pos_y]
        x_color = "white" if x_bit == "1" else "black"
        y_color = "white" if y_bit == "1" else "black"
        print(f"x: {x_color}, y: {y_color}")
