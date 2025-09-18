import struct


def float_to_mantissa_bits(value, include_implicit=True):
    """
    Convert a Python float to its IEEE 754 double-precision mantissa bits.
    If include_implicit is True, prepend the implicit leading '1' for normalized numbers
    to get 53 bits; otherwise return the 52 fractional bits.
    """
    # Pack float into IEEE 754 big-endian double
    packed = struct.pack("!d", value)
    # Unpack into a 64-bit integer
    bits_int = struct.unpack("!Q", packed)[0]
    # Convert to 64-character binary string
    bits_str = format(bits_int, "064b")
    # Extract exponent bits (bits 1–11) to detect denormalized numbers
    exponent_bits = bits_str[1:12]
    exponent_value = int(exponent_bits, 2)
    # Extract the 52 fractional bits
    frac_bits = bits_str[12:]
    # Prepend implicit bit if normalized
    if include_implicit and exponent_value != 0:
        return "1" + frac_bits  # 53 bits
    else:
        return frac_bits  # 52 bits for denormals or when excluding implicit


def build_bitstream(values, bit_positions, include_implicit=True):
    """
    Given:
      values         — list of float values
      bit_positions  — tuple of two indices (0-based) into the mantissa bit string
      include_implicit — whether to include the implicit leading bit
    Returns:
      A string of '0' and '1' bits concatenated in the order of values.
    """
    bitstream = []
    for v in values:
        mant = float_to_mantissa_bits(v, include_implicit)
        # Extract the two marker bits
        bitstream.append(mant[bit_positions[0]])
        bitstream.append(mant[bit_positions[1]])
    return "".join(bitstream)


def bits_to_bytes(bitstream):
    """
    Convert a bitstream string into a bytes object, padding with zeros if needed.
    """
    # Pad length to multiple of 8
    padding = (-len(bitstream)) % 8
    bitstream_padded = bitstream + "0" * padding
    # Convert each 8 bits into a byte
    return bytes(
        int(bitstream_padded[i : i + 8], 2) for i in range(0, len(bitstream_padded), 8)
    )


def try_decode(bit_bytes):
    """
    Attempt to decode bytes as ASCII and as XOR against common keys.
    """
    # Direct ASCII
    try:
        print("ASCII:", bit_bytes.decode("ascii"))
    except UnicodeDecodeError:
        print("ASCII: <non-printable bytes>")
    # Try single-byte XOR keys
    for key in range(256):
        xored = bytes(b ^ key for b in bit_bytes)
        if all(32 <= c < 127 for c in xored):  # printable range
            print(f"XOR 0x{key:02x}:", xored.decode("ascii"))


# Example usage:
if __name__ == "__main__":
    import re

    coords = []
    with open("sus.txt", "r") as f:
        for line in f:
            floats = re.findall(
                r"([-+]?\d*\.\d+(?:[eE][-+]?\d+)?|[-+]?\d+(?:[eE][-+]?\d+))", line
            )
            for value_str in floats:
                try:
                    coords.append(float(value_str))
                except Exception:
                    pass
    # Choose two mantissa bit positions (e.g., 10 and 20)
    bit_positions = (10, 20)
    # Build the combined bitstream
    stream = build_bitstream(coords, bit_positions, include_implicit=True)
    # Convert to bytes
    data_bytes = bits_to_bytes(stream)
    # Attempt decoding
    try_decode(data_bytes)
