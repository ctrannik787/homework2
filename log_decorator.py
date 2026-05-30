import os
import sys
from collections import defaultdict

def sorted_files_by_extension(path):
    groups = defaultdict(list)
    for name in os.listdir(path):
        full = os.path.join(path, name)
        if os.path.isfile(full):
            ext = os.path.splitext(name)[1]
            groups[ext].append(name)

    result = []
    for ext in sorted(groups.keys()):
        for name in sorted(groups[ext]):
            result.append(name)
    return result

def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        return
    path = argv[0]
    for name in sorted_files_by_extension(path):
        print(name)

if __name__ == '__main__':
    main()
