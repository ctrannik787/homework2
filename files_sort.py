import os
import sys

def find_file(root, filename):
    for dirpath, _, files in os.walk(root):
        if filename in files:
            return os.path.join(dirpath, filename)
    return None

def read_first_lines(path, n= 5):
    lines = []
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for _ in range(n):
            line = f.readline()
            if not line:
                break
            lines.append(line.rstrip("\n"))
    return lines

def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        return
    filename = argv[0]
    root = os.path.dirname(os.path.abspath(__file__))
    found = find_file(root, filename)
    if found is None:
        print(f"Файл {filename} не найден")
        return
    for line in read_first_lines(found, 5):
        print(line)

if __name__ == '__main__':
    main()
