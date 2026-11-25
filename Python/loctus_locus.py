n = int(input())

years = []
for i in range(n):
    y, c1, c2 = map(int, input().split())
    years.append(y + (c1 if c1 == c2 else c1 * c2))

years.sort()

for year in years:
    if year > 2021:
        print(year)
        break
