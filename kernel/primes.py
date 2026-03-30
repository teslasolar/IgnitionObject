# primes.py - Prime recursion spine p^k(1)
# The backbone of ASS-OS. Every depth is a prime.
# Jython 2.7

import math

# p^k(1) = {1, 2, 3, 5, 11, 31, 127, 709}
SPINE = [1, 2, 3, 5, 11, 31, 127, 709]

# p^k(2) for cross-reference
SPINE_2 = [2, 3, 5, 11, 31, 127, 709, 5381]

# p^k(3)
SPINE_3 = [3, 5, 11, 31, 127, 709, 5381, 52711]

# Total registers = sum(SPINE[1:]) = 888
TOTAL_REGISTERS = sum(SPINE[1:])


def is_prime(n):
    """Primality test."""
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def nth_prime(n):
    """Return the nth prime (1-indexed: nth_prime(1)=2)."""
    count = 0
    candidate = 1
    while count < n:
        candidate += 1
        if is_prime(candidate):
            count += 1
    return candidate


def prime_at_depth(k, seed=1):
    """Compute p^k(seed) - the kth iterated prime index.
    p^0(1)=1, p^1(1)=2, p^2(1)=3, p^3(1)=5, etc."""
    val = seed
    for _ in range(k):
        val = nth_prime(val)
    return val


def factorize(n):
    """Prime factorization. Returns list of (prime, exponent)."""
    factors = []
    d = 2
    while d * d <= n:
        exp = 0
        while n % d == 0:
            n //= d
            exp += 1
        if exp > 0:
            factors.append((d, exp))
        d += 1
    if n > 1:
        factors.append((n, 1))
    return factors


def trace_product(opcodes):
    """Encode execution trace as product of prime opcodes."""
    product = 1
    for op in opcodes:
        product *= op
    return product


def decode_trace(product):
    """Decode trace product back to opcodes via factorization."""
    return factorize(product)
