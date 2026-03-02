m, n = map(int, input().split())
# print(*[0] * (n))
print(m, *[0] * (n - 1))