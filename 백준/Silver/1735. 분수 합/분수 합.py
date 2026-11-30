a, b = map(int, input().split())
c, d = map(int, input().split())

num = a * d + c * b
den = b * d

x, y = num, den
while y != 0:
    x, y = y, x % y

g = x
print(num // g, den // g)