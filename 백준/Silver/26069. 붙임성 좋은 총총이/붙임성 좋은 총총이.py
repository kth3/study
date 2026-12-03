n = int(input())
arr = {'ChongChong'}

for _ in range(n):
    a, b = input().split()

    if a in arr or b in arr:
        arr.add(a)
        arr.add(b)

print(len(arr))