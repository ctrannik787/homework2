import random
import math

def circle_square_mk(r, n):
    inside = 0
    for _ in range(n):
        x = random.uniform(-r, r)
        y = random.uniform(-r, r)
        if x * x + y * y <= r * r:
            inside += 1
    return (inside / n) * (2 * r) * (2 * r)

if __name__ == '__main__':
    r = float(input())
    n = int(input())
    print(circle_square_mk(r, n))
    print(math.pi * r * r)
