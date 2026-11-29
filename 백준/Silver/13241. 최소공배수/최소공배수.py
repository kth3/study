import sys

def gcd(a, b):
    while b > 0:
        a, b = b, a % b
    return a

input = sys.stdin.readline
a, b = map(int, input().split())

print((a * b) // gcd(a, b))