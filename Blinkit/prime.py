#!/usr/bin/env python3
import sys
import math

def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def main():
    if len(sys.argv) > 1:
        for token in sys.argv[1:]:
            try:
                n = int(token)
            except ValueError:
                print(f"{token}: not an integer")
                continue
            print(f"{n}: {'prime' if is_prime(n) else 'not prime'}")
    else:
        try:
            n = int(input("Enter an integer: ").strip())
        except ValueError:
            print("Invalid integer")
            return
        print(f"{n}: {'prime' if is_prime(n) else 'not prime'}")

if __name__ == "__main__":
    main()