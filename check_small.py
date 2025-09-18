import re

bits = []
with open("rotary-precision.txt") as f:
    for line in f:
        if line.startswith("G0"):
            # find all floats
            vals = re.findall(r"X([0-9.eE+-]+)\s+Y([0-9.eE+-]+)", line)
            if vals:
                x, y = map(float, vals[0])
                bits.append("1" if x != 0.0 else "0")
                bits.append("1" if y != 0.0 else "0")

# group bits into bytes
flag = ""
for i in range(0, len(bits), 8):
    byte = bits[i : i + 8]
    if len(byte) < 8:
        break
    flag += chr(int("".join(byte), 2))

print(flag)

import struct


def float_lsb_ieee754(val):
    # Get raw IEEE 754 binary representation (as 32-bit float)
    packed = struct.pack("f", val)
    bits = "".join(f"{byte:08b}" for byte in packed)
    return bits[-1]  # LSB of mantissa


def float_lsb_decimal(val):
    s = str(val)
    if "." in s:
        dec = s.split(".")[-1]
        if dec:
            return dec[-1]
    return "0"


ieee_bits = []
decimal_bits = []
with open("rotary-precision.txt") as f:
    for line in f:
        if line.startswith("G0"):
            # find all floats
            vals = re.findall(r"X([0-9.eE+-]+)\s+Y([0-9.eE+-]+)", line)
            if vals:
                x, y = map(float, vals[0])
                ieee_bits.append(float_lsb_ieee754(x))
                ieee_bits.append(float_lsb_ieee754(y))
                decimal_bits.append(float_lsb_decimal(x))
                decimal_bits.append(float_lsb_decimal(y))

# group bits into bytes for IEEE 754
flag_ieee = ""
for i in range(0, len(ieee_bits), 8):
    byte = ieee_bits[i : i + 8]
    if len(byte) < 8:
        break
    flag_ieee += chr(int("".join(byte), 2))

# group digits into bytes for decimal LSB (treat as bits if 0/1, else show raw digits)
flag_decimal = ""
for i in range(0, len(decimal_bits), 8):
    byte = decimal_bits[i : i + 8]
    if all(b in "01" for b in byte) and len(byte) == 8:
        flag_decimal += chr(int("".join(byte), 2))
    else:
        flag_decimal += "".join(byte)

print("IEEE 754 LSB extracted flag:", flag_ieee)
print("Decimal digit LSB extracted flag:", flag_decimal)
