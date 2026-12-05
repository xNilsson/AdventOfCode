print(chr(27)+'[2j')
print('\033c')
f = open('02.test', 'r')
f = open('02.input', 'r')
lines = [x.strip() for x in f.readlines()]
pattern= 'roygbv'

def part1(line):
    step=0
    idx = 0
    while idx < len(line):
        step += 1
        if pattern[step % len(pattern)] == line[idx]:
            idx += 1
    return step

def value_of(letter):
    return (pattern.index(letter) - 1) % len(pattern)

def rearrange(line):
    return sorted(line, key=value_of, reverse=True)

#lines = ['rybryb', 'vrvbvg', 'groovyyoyo', 'roygbvroygbvroygbv']
for line in lines:
    step = part1(line)
    print(f'Part 1: {line[:20]}... -> {step}')
    step = part1(rearrange(line))
    print(f'Part 2: {line[:20]}... -> {step}')

