import sys

def hexdump(file):
    try:
        with open(file, "rb") as f:
            offset = 0
            while chunk := f.read(16):
                hex_part = " ".join(f"{b:02X}" for b in chunk)
                ascii_part = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
                print(f"{offset:08X}  {hex_part:<48}  {ascii_part}\n")
                offset += 16
    except FileNotFoundError:
        print("File not found")
    except Exception as err:
        print(f'err: {err}')

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: HexDump.py <file>")
    else:
        hexdump(sys.argv[1])