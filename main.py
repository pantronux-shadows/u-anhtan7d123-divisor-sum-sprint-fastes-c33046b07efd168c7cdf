import os
import sys
from math import gcd


def _sieve(limit):
    bs = bytearray(b"\x01") * (limit + 1)
    bs[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if bs[i]:
            bs[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i in range(2, limit + 1) if bs[i]]


PRIMES = _sieve(1000)
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 4:
        return n > 1
    d = n - 1
    s = 0
    while not (d & 1):
        d >>= 1
        s += 1
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    if not (n & 1):
        return 2
    c = 1
    while True:
        y = 2
        m = 128
        g = r = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            q = 1
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > m:
                    lim = m
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    d = rho(n)
    factor(d, out)
    factor(n // d, out)


def sigma(x):
    n = x
    fac = []
    for p in PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            fac.append((p, e))
    if n > 1:
        factor(n, fac)
    res = 1
    i = 0
    ln = len(fac)
    while i < ln:
        p = fac[i]
        if isinstance(p, tuple):
            res *= (pow(p[0], p[1] + 1) - 1) // (p[0] - 1)
            i += 1
            continue
        e = 1
        j = i + 1
        while j < ln and fac[j] == p:
            e += 1
            j += 1
        res *= (pow(p, e + 1) - 1) // (p - 1)
        i = j
    return res


def main():
    ind = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outd = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [f for f in os.listdir(ind) if f.endswith(".in")]
    with open(os.path.join(ind, names[0]), "r") as f:
        vals = list(map(int, f.read().split()))
    n = vals[0]
    xs = vals[1 : n + 1]
    with open(os.path.join(outd, names[0][:-3] + ".out"), "w") as f:
        f.write("\n".join(str(sigma(x)) for x in xs))
        f.write("\n")


main()
