print(chr(27)+'[2j')
print('\033c')
f = open('05.test', 'r')
f = open('05.input', 'r')
lines = [x.strip() for x in f.readlines()]

from functools import partial
from math import floor
import sys
sys.setrecursionlimit(100000)

def append_digit(a, value): 
    v = '' if value == '0' else value
    return v + str(a)
def mul(a, value): return str(int(value)*a)
def div(a, value): return str(floor(int(value)/a))
def replace(a, b, value): return value.replace(a,b)
def oct(value): return str(format(int(value), 'o'))
def bksp(value): return str(floor(int(value)/10))

line = lines[0]
rules = [x.split(']')[0] for x in line.split('[') if x != '']
ops = []
for rule in rules:
    #print(f'Rule: {rule}')
    if rule == 'oct':
        ops.append((rule, oct))
    elif rule == 'bksp':
        ops.append((rule, bksp))
    elif len(rule) == 1:
        ops.append((rule, partial(append_digit, int(rule))))
    elif len(rule) > 2:
        [a,b] = rule.split('->')
        ops.append((rule, partial(replace, a, b)))
    elif rule[0] == '*':
        ops.append((rule, partial(mul, int(rule[1:]))))
    elif rule[0] == '/':
        ops.append((rule, partial(div, int(rule[1:]))))
    else:
        print('ERROR:', rule)
        exit()

def run(ops, init_value, hist, level=1, visited=set()):
    if level == 0: return set()
    if init_value in visited: return set()
    visited.add(init_value)
    values = set()
    for (name, op) in ops:
        new_hist = hist + [(name, op)]
        value = op(init_value)
        if int(value) > 9999: continue
        values.add(value)
        subvalues = run(ops, value, new_hist, level-1, visited)
        values.update(subvalues)
        #print(f'{new_hist} Op: {value} -> {name} -> {value}')
    return values

res = run(ops, '0', [], 1)
tot = 0
for v in sorted([int(x) for x in list(res)]):
    tot += v
print(f'Part1: {tot}')

res = run(ops, '0', [], 99999, set())
tot = 0
for v in sorted([int(x) for x in list(res)]):
    tot += v
print(f'Part2: {tot}')

