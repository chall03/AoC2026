with open("part1Input.txt") as f:
    data = f.read()

def_val = 0
keys = data.splitlines()
counter = dict.fromkeys(keys, def_val)

for i in keys:
    counter[i] += 1

answer = 1
top_three = sorted(counter, key=counter.get, reverse=True)[:3]

for i in top_three:
    answer *= int(i)

print(answer)