import re

def _format_phone(s):
    digits = re.sub(r"\D", "", s)
    digits = digits[-10:]
    return f"+7 ({digits[0:3]}) {digits[3:6]}-{digits[6:8]}-{digits[8:10]}"

def sort_phone(l):
    formatted = [_format_phone(x) for x in l]
    return sorted(formatted)

if __name__ == '__main__':
    l = [input() for _ in range(int(input()))]
    print(*sort_phone(l), sep='\n')