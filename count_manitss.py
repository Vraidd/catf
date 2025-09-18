# Given a list of 64-bit IEEE-754 binary strings:
binaries = [
    "0011100000000101110000000001100001000000000000000000000000000000",
    "0011100000000101110000000001100111000000000000000000000000000000",
    "0011011111111100000000000001100010000000000000000000000000000000",
    # … (all your sample binaries)
]

# Step 1: Extract the 52-bit mantissa from each (bits 12–63).
mantissas = [b[12:] for b in binaries]

# Step 2: For each mantissa bit position 0–51, count how often it is '1'.
bit_counts = [0] * 52
total = len(mantissas)
for m in mantissas:
    for i, bit in enumerate(m):
        if bit == "1":
            bit_counts[i] += 1

# Step 3: Compute “variation score” = min(count, total-count) for each bit.
variation = [min(c, total - c) for c in bit_counts]

# Step 4: Sort positions by highest variation (closest to total/2).
positions = sorted(range(52), key=lambda i: variation[i], reverse=True)

print("Top candidate mantissa positions by variation:")
for pos in positions[:10]:
    freq = bit_counts[pos]
    print(f" Bit {pos}: {freq}/{total} ones ({variation[pos]} variability)")

# Step 5: Try extracting your stego channel from the top two positions.
pos1, pos2 = positions[0], positions[1]
bitstream = "".join(m[pos1] + m[pos2] for m in mantissas)

# Pad and convert to bytes
pad = (-len(bitstream)) % 8
bitstream += "0" * pad
data = bytes(int(bitstream[i : i + 8], 2) for i in range(0, len(bitstream), 8))

print("Decoded ASCII:", data.decode("ascii", errors="replace"))
