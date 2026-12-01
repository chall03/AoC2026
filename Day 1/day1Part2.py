f = open("part1Input.txt")
input = f.read()
def_val = 0
current = 0

keys = input.splitlines()

counter = dict.fromkeys(keys, def_val)

for i in keys:
    current = counter.get(i)
    current += 1
    counter.update({i: current})
    current = 0

answer = 1
top_three = sorted(counter, key=counter.get)[:3]

for i in top_three:
    answer *= int(i)

print(answer)