# text = "NWERC"
# text = "NWERCCERC"
# text = "NWENWERCRC"
# text = "NWERCWERNWERC"

# COunt as long as not new word = 1

# if N next has to be W if not New word if W next has to be E else new word If R next has to be C or new word if C always new word.

text = input()

count = 0

for i in range(len(text)):
    match text[i]:
        case "N":
            if text[i + 1] != "W":
                count += 1
        case "W":
            if text[i + 1] != "E":
                count += 1
        case "E":
            if text[i + 1] != "R":
                count += 1
        case "R":
            if text[i + 1] != "C":
                count += 1
        case "C":
            count += 1

print(count)
