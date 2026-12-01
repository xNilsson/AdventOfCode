from collections import Counter

lines = [ x.strip() for x in open('01.test').readlines()]
lines = [ x.strip() for x in open('01.input').readlines()]

c = Counter(lines)
most_common = c.most_common()

solution_1 = 1
for value, count in most_common[:3]:
    solution_1 = int(value)*solution_1
print('Part1:', solution_1)

solution_2 = 1
most_common.reverse()
for value, count in most_common[:3]:
    solution_2 = int(value)*solution_2
print('Part2:',solution_2)
