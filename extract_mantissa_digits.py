import re
import struct

# This script extracts mantissa digits from all floats in scientific notation in sus.txt
with open("sus.txt", "r") as f:
    for line in f:
        floats = re.findall(
            r"([-+]?\d*\.\d+(?:[eE][-+]?\d+)?|[-+]?\d+(?:[eE][-+]?\d+))", line
        )
        if len(floats) >= 2:
            x_str, y_str = floats[0], floats[1]
            try:
                x = float(x_str)
                y = float(y_str)
                x_bits = "".join(f"{byte:08b}" for byte in struct.pack(">d", x))
                y_bits = "".join(f"{byte:08b}" for byte in struct.pack(">d", y))
                print(y_bits)
                # print("y_bits")
                # print(y_bits)
            except Exception as e:
                print(f"Error converting {x_str} or {y_str}: {e}")
