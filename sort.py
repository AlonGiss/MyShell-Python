import sys


def sort(text):
    lines = text.splitlines()
    return sorted(lines)

def main():
    a = sys.stdin
    sys.stdout.write("".join(sorted(a)))

if __name__ == '__main__':
    main()