# Example extraction approach
def extract_whitespace_data(filename):
    with open(filename, "r") as f:
        lines = f.readlines()

    binary_data = ""
    for line in lines:
        # Extract trailing whitespace
        trailing = line.rstrip("\n").rstrip(" \t")
        whitespace = line.rstrip("\n")[len(trailing) :]

        # Convert spaces/tabs to binary
        for char in whitespace:
            if char == " ":
                binary_data += "0"
            elif char == "\t":
                binary_data += "1"

    return binary_data


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("Usage: python check_whitespace.py <filename>")
        sys.exit(1)
    filename = sys.argv[1]
    binary = extract_whitespace_data(filename)
    print("Extracted binary data:", binary)
