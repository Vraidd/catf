import struct
from collections import Counter


def read_ieee_lines(filename):
    """
    Read a file of 64-bit IEEE-754 binary strings (one per line),
    stripping whitespace.
    """
    with open(filename, "r") as f:
        return [line.strip() for line in f if line.strip()]


def extract_mantissa(bits64, include_implicit=True):
    """
    Given a 64-character string of bits:
      bits64[0]      = sign
      bits64[1:12]   = exponent (11 bits)
      bits64[12:64]  = fraction (52 bits)
    Return the mantissa bits (52 or 53 length if include_implicit).
    """
    exp_bits = bits64[1:12]
    frac_bits = bits64[12:]
    exp_val = int(exp_bits, 2)
    if include_implicit and exp_val != 0:
        # normalized number: implicit leading 1
        return "1" + frac_bits  # 53 bits
    else:
        # denormalized or explicit only
        return frac_bits  # 52 bits


def variability_analysis(mantissas):
    """
    Given a list of mantissa bit-strings (each same length),
    compute variability count for each bit position.
    Return positions sorted by highest variability.
    """
    total = len(mantissas)
    bitlen = len(mantissas[0])
    counts = [0] * bitlen
    for m in mantissas:
        for i, b in enumerate(m):
            if b == "1":
                counts[i] += 1
    # variability = min(count, total-count)
    variation = [min(c, total - c) for c in counts]
    # sort positions by descending variation
    positions = sorted(range(bitlen), key=lambda i: variation[i], reverse=True)
    return positions, counts, variation


def extract_bitstream(mantissas, pos_list):
    """
    Given mantissas and a list of bit positions to use in sequence,
    produce a concatenated bitstream string.
    E.g., pos_list = [pos_x, pos_y] to interleave X/Y bits.
    """
    bits = []
    for m in mantissas:
        for pos in pos_list:
            bits.append(m[pos])
    return "".join(bits)


def bits_to_bytes(bitstream):
    """
    Pad bitstream to multiple of 8 and convert to bytes.
    """
    pad = (-len(bitstream)) % 8
    bitstream += "0" * pad
    return bytes(int(bitstream[i : i + 8], 2) for i in range(0, len(bitstream), 8))


def try_decode(data_bytes):
    """
    Print direct ASCII and single-byte XOR candidates.
    """
    print("Direct ASCII:", data_bytes.decode("ascii", errors="replace"))
    for key in range(256):
        xored = bytes(b ^ key for b in data_bytes)
        if all(32 <= c < 127 for c in xored):
            print(f"XOR 0x{key:02x}:", xored.decode("ascii"))


if __name__ == "__main__":
    # 1. Load your X (and optionally Y) IEEE-754 binaries
    x_bins = read_ieee_lines("y-coordinate_ieee.txt")
    # If you have a y file, uncomment:
    # y_bins = read_ieee_lines("y-coordinate_ieee.txt")

    # 2. Extract mantissas
    x_mants = [extract_mantissa(b) for b in x_bins]
    # y_mants = [extract_mantissa(b) for b in y_bins]

    # 3. Variability analysis to find candidate bit positions
    positions, counts, variation = variability_analysis(x_mants)
    print("Top 10 candidate bit positions (most variable):", positions[:10])

    # 4. Choose your stego positions (e.g. positions[0], positions[1])
    pos_x = positions[0]
    # If Y present:
    # y_positions, _, _ = variability_analysis(y_mants)
    # pos_y = y_positions[0]

    # 5. Show each line as a pixel (0=black, 1=white)
    print("Picture representation (⬛=black, ⬜=white):")
    for m in x_mants:
        bit = m[pos_x]
        pixel = "⬜" if bit == "1" else "⬛"
        print(pixel)
