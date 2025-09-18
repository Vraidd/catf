import re


def extract_lsb_from_x(gcode_lines):
    bits = []
    # Regex to find X coordinates in G-code lines
    x_regex = re.compile(r"E([-+]?[0-9]*\.?[0-9]+)")

    for line in gcode_lines:
        match = x_regex.search(line)
        if match:
            value = float(match.group(1))
            # Multiply by 10000 (or appropriate scale) to convert to int, preserving precision
            int_value = int(value * 10000)
            lsb = int_value & 1  # Extract LSB
            bits.append(str(lsb))

    # Group bits into bytes of 8 bits
    message = ""
    for i in range(0, len(bits), 8):
        byte_bits = bits[i : i + 8]
        if len(byte_bits) < 8:
            break
        byte = int("".join(byte_bits), 2)
        message += chr(byte)

    return message


# use with a file
def extract_lsb(file_path="rotary-precision.txt"):
    with open(file_path, "r") as f:
        gcode_lines = f.readlines()
    message = extract_lsb_from_x(gcode_lines)
    return message


hidden_message = extract_lsb()
print(f"Extracted message from X coordinates: {hidden_message}")
