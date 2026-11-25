def num_less_than_zero():
    for temp in temps:
        if temp >= 0:
            return temps.index(temp)
    return n


n = input()

temps = list(map(int, input().split()))
temps.sort()

print(num_less_than_zero())
