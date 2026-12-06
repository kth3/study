N, K = map(int, input().split())
coins = []
for _ in range(N):
    coins.append(int(input()))

cnt = 0

for i in range(N - 1, -1, -1):
    if coins[i] <= K:
        cnt += K // coins[i]
        K %= coins[i]
    if K == 0:
        break

print(cnt)