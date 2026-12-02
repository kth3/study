import sys

input = sys.stdin.readline

n = int(input())
arr = set()
ans = 0

for _ in range(n):
    name = input().strip()
    if name == "ENTER":
        ans += len(arr)
        arr.clear()
    else:
        arr.add(name)

ans += len(arr)
print(ans)