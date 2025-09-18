import re


def decode_tiny_coords(gcode_lines):
    bits = []
    for line in gcode_lines:
        if line.startswith("G0"):
            coords = re.findall(r"[Y]([-+]?[0-9]*\.?[0-9]+e[-+]?[0-9]+)", line)
            for val in coords:
                fval = float(val)
                int_val = int(
                    fval * 1e39
                )  # Scale float to int based on exponent magnitude
                bits.append(str(int_val & 1))  # Extract LSB

    # Group bits in bytes
    message = ""
    for i in range(0, len(bits), 8):
        byte_bits = bits[i : i + 8]
        if len(byte_bits) < 8:
            break
        byte = int("".join(byte_bits), 2)
        message += str(byte)
        # message += chr(byte)

    return message


# use with file
def extract_lsb(file_path="rotary-precision.txt"):
    with open(file_path, "r") as f:
        gcode_lines = f.readlines()
    message = decode_tiny_coords(gcode_lines)
    return message


hidden_message = extract_lsb()
print(f"Extracted message from tiny coords: {hidden_message}")
