import re
import struct


# This script reads a file, extracts all float values, and prints their IEEE 754 32-bit binary representation and LSB.
def print_float_bits(filename):
    with open(filename, "r") as f:
        for line in f:
            # Find all floats in the line
            floats = re.findall(r"[-+]?[0-9]*\.?[0-9]+(?:[eE][-+]?[0-9]+)?", line)
            for value_str in floats:
                try:
                    value = float(value_str)
                    packed = struct.pack("f", value)
                    bits = "".join(f"{byte:08b}" for byte in packed)
                    print(f"Value: {value_str} | IEEE754: {bits} | LSB: {bits[-1]}")
                except Exception:
                    continue


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("Usage: python expand_float_bits.py <filename>")
        sys.exit(1)
    filename = sys.argv[1]
    print_float_bits(filename)
