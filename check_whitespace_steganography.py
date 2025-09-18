import sys
import re


# Usage: python check_whitespace_steganography.py <gcode_file>
def check_whitespace_steganography(file_path):
    suspicious_lines = []
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        for idx, line in enumerate(f, 1):
            # Check for trailing spaces/tabs
                trailing_match = re.search(r"([ \t]+)$", line)
                if trailing_match:
                    binary = whitespace_to_binary(trailing_match.group(1))
                    suspicious_lines.append((idx, "Trailing whitespace", binary))
            # Check for multiple consecutive spaces/tabs between words
                between_match = re.search(r"([ \t]{2,})", line.strip())
                if between_match:
                    binary = whitespace_to_binary(between_match.group(1))
                    suspicious_lines.append((idx, "Extra spaces/tabs between commands", binary))
            # Check for lines with only whitespace
            if line.strip() == "" and line != "\n":
                    binary = whitespace_to_binary(line.rstrip('\n'))
                    suspicious_lines.append((idx, "Line with only whitespace", binary))
    return suspicious_lines

    def whitespace_to_binary(whitespace_seq):
        return ''.join('0' if c == ' ' else '1' for c in whitespace_seq if c in [' ', '\t'])

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python check_whitespace_steganography.py <gcode_file>")
        sys.exit(1)
    file_path = sys.argv[1]
    results = check_whitespace_steganography(file_path)
    if results:
        print("Suspicious whitespace detected:")
        for line_num, reason, binary in results:
                print(f"Line {line_num}: {reason} | Binary: {binary}")
    else:
        print("No suspicious whitespace patterns detected.")
