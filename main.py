#!/usr/bin/env python3
"""sigma(X), the sum of positive divisors, for up to 128 integers X < 2^62.

Trial division by small primes, deterministic Miller-Rabin for 64-bit
integers, and Brent's Pollard rho with batched gcd for the hard remainder.
Reads /input/<id>.in and writes /output/<id>.out (MAKEFUN_INPUT_DIR /
MAKEFUN_OUTPUT_DIR override the directories); falls back to stdin/stdout
when there is no input directory, for local testing.
"""
import os
import sys
from collections import Counter
from math import gcd, isqrt


def _small_primes(limit=1000):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i, v in enumerate(sieve) if v]


PRIMES = _small_primes()
# Deterministic Miller-Rabin bases for n < 2^64 (Sinclair's set); catches
# strong pseudoprimes and Carmichael numbers that fool small prime bases.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n % 2 == 0:
        return n == 2
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if not a:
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
    """A nontrivial factor of composite n, via Brent's Pollard rho."""
    if n % 2 == 0:
        return 2
    # Vary the polynomial with n so no single unlucky x^2 + c (e.g. the
    # classic x^2 + 1 from 2) can stall every hard case; retry with c + 1.
    c = 1 + n % 89
    while True:
        y, g, r, q = 2, 1, 1, 1
        x = ys = 0
        while g == 1 and r <= 1 << 20:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                # Batch 128 differences per gcd; gcd ignores the sign, so
                # no abs() is needed in this hot loop.
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:  # batch caught both factors: replay it step by step
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if 1 < g < n:
            return g
        c += 1


def factor(n, out):
    """Append the prime factors of n (with multiplicity) to out."""
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    r = isqrt(n)
    if r * r == n:  # prime squares would otherwise cost rho ~sqrt(p) steps
        factor(r, out)
        factor(r, out)
        return
    d = rho(n)
    factor(d, out)
    factor(n // d, out)


def sigma(x):
    n, fac = x, []
    for p in PRIMES:
        if p * p > n:
            break
        while n % p == 0:
            fac.append(p)
            n //= p
    if n > 1:
        factor(n, fac)
    result = 1
    for p, e in Counter(fac).items():
        result *= (p ** (e + 1) - 1) // (p - 1)
    return result


def solve(data):
    nums = list(map(int, data))
    cache, lines = {}, []
    for x in nums[1 : 1 + nums[0]] if nums else []:
        if x not in cache:
            cache[x] = sigma(x)
        lines.append(str(cache[x]))
    return "\n".join(lines) + ("\n" if lines else "")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
        with open(os.path.join(in_dir, name), "rb") as fh:
            answer = solve(fh.read().split())
    except (OSError, StopIteration):
        sys.stdout.write(solve(sys.stdin.buffer.read().split()))
        return
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(answer)


if __name__ == "__main__":
    main()
