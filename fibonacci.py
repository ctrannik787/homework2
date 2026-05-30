def _prod_range(a, b):
    if a > b:
        return 1
    if a == b:
        return a
    if b - a == 1:
        return a * b
    m = (a + b) // 2
    return _prod_range(a, m) * _prod_range(m + 1, b)

def fact_rec(n):
    if not isinstance(n, int):
        raise TypeError("n must be int")
    if n < 1:
        raise ValueError("n must be >= 1")
    return _prod_range(1, n)

def fact_it(n):
    if not isinstance(n, int):
        raise TypeError("n must be int")
    if n < 1:
        raise ValueError("n must be >= 1")
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res

if __name__ == '__main__':
    import sys, time
    n = int(sys.argv[1]) if len(sys.argv) > 1 else int(input())

    t0 = time.perf_counter()
    r1 = fact_it(n)
    t1 = time.perf_counter()

    t2 = time.perf_counter()
    r2 = fact_rec(n)
    t3 = time.perf_counter()

    print(r1)
    print(r2)
    print(t1 - t0)
    print(t3 - t2)
