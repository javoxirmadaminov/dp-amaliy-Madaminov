def zinapoya(n):
    w = [0] * (n + 1)
    w[0] = 1
    if n >= 1:
        w[1] = 1
    for i in range(2, n + 1):
        w[i] = w[i - 1] + w[i - 2]
    return w[n]

print(zinapoya(10))  # 89