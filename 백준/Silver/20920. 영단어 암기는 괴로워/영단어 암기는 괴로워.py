import sys
input = sys.stdin.readline

n, m = map(int, input().split())
word_cnt = {}

for _ in range(n):
    txt = input().rstrip()
    if len(txt) >= m:
        word_cnt[txt] = word_cnt.get(txt, 0) + 1

sorted_words = sorted(word_cnt.keys(), key=lambda x: (-word_cnt[x], -len(x), x))

print('\n'.join(sorted_words))