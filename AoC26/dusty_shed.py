from collections import Counter

with open("AoC26/id_list.txt", "r") as file:
    numbers = [int(x) for x in file.read().split()]

counts = Counter(numbers)

top_three_items = [item for item, count in counts.most_common(3)]

print(top_three_items[0] * top_three_items[1] * top_three_items[2])

bot_three_items = [item for item, count in counts.most_common()[-3:]]

print(bot_three_items[0] * bot_three_items[1] * bot_three_items[2])
