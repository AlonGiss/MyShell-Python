import subprocess
import sys


def find(txt,what_to_find):
    output = ''
    for line in txt.splitlines():
        if  what_to_find in line:
            output += line + '\n'
    return output

if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(1)

    what_to_find = sys.argv[1]

    for line in sys.stdin:
        if what_to_find in line:
            try:
                sys.stdout.write(line)
            except (BrokenPipeError, OSError):
                sys.exit(0)

