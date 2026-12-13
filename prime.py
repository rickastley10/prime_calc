import time


def is_prime(i):
    if i < 2:
        return False
    if i == 2:
        return True
    if i % 2 == 0:
        return False

    x = 3
    while x * x <= i:
        if i % x == 0:
            return False
        x += 2
    return True


start = time.perf_counter()

primes = []


for i in range(1000000):
    if is_prime(i):
        primes.append(i)
        print(i, end="\r")


end = time.perf_counter()

print(f"Found {len(primes)} primes in {end - start:.4f} seconds")
