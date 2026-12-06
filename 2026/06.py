print(chr(27)+'[2j')
print('\033c----------')
f = open('06.input', 'r')
f = open('06.test', 'r')
lines = [x.strip() for x in f.readlines()]

from collections import defaultdict
from math import sqrt

corners = set()
edges = set()
conns = defaultdict(set)
dists = defaultdict(dict)
ids = set()
for line in lines:
    print(line)
    [a, dest] = line.split('-')
    dest = dest.split(',')
    for d in dest:
        conns[a].add(d)
        conns[d].add(a)
        dists[a][d] = 1
        dists[d][a] = 1
        ids.update([a,d])

for c in conns:
    if len(conns[c]) == 2:
        corners.add(c)
        edges.add(c)
    if len(conns[c]) == 3:
        edges.add(c)


def connects_to(conns, p):
    return conns[p]

width = int(sqrt(len(ids)))
print(f'({width}x{width})')

def print_map(grid):
    for y in range(width):
        line = ''
        for x in range(width):
            line += '--'
            line += '?' if (x,y) not in grid else grid[(x,y)]
            line += '--'
        print(line)

def build(corner_id, dir_top):
    grid = {}
    ref = {} 
    first_corner = sorted(list(corners))[corner_id]
    for y in range(width):
        for x in range(width):
            #print_map(grid)
            if (x,y) == (0,0):
                grid[(0,0)] = first_corner
                ref[first_corner] = (0,0)
                continue
            if (y) == (0):
                p = grid[(x-1,y)]
                one_of = conns[p]
                nxt = sorted([x for x in one_of if x not in ref and (x in edges)])
                nxt = nxt[dir_top] if len(nxt) > 1 else nxt[0]
                #print(f'TOP ROW: {p} should be one_of {one_of} - {nxt}')
                grid[(x,y)] = nxt 
                ref[nxt] = (x,y) 
                continue
            if x == 0 or x == width:
                p = grid[(x,y-1)]
                one_of = conns[p]
                nxt = [x for x in one_of if x not in ref and (x in edges)]
                #print(f'SIDE ROW: {p} should be one_of {one_of} - {nxt}')
                grid[(x,y)] = nxt[0]
                ref[nxt[0]] = (x,y) 
                continue
            px = grid[(x-1,y)]
            py = grid[(x,y-1)]
            one_of = conns[px].intersection(conns[py])
            nxt = [x for x in one_of if x not in ref]
            #print(f'MIDDLE: {px}-{py} should be one_of {one_of} - {nxt}')
            grid[(x,y)] = nxt[0]
            ref[nxt[0]] = (x,y) 
    
    #print_map(grid)
    
    middle = grid[(width//2, width//2)]
    #print(f'Middle: {middle}')
    return grid, ref, middle


c1, c2, c3 = (11,20), (10,22), (12,20)
search = '7'

#c1, c2, c3 = (47,30), (29,59), (56,35)
#search = '2026'
def solve():
    for corner in range(4):
        for col in range(2):
            grid,ref, middle = build(corner,col)
            id1, id2, id3 = ref['1'], ref['2'], ref['3']
            dx,dy = (c1[0] - id1[0] , c1[1] - id1[1])
            
            d1_2 = (id1[0] - id2[0] , id1[1] - id2[1])
            d1_3 = (id1[0] - id3[0] , id1[1] - id3[1])
            c1_2 = (c1[0] - c2[0] , c1[1] - c2[1])
            c1_3 = (c1[0] - c3[0] , c1[1] - c3[1])
            if d1_2 == c1_2 and d1_3 == c1_3:
                print('-'*20, 'FOUND')
                print(f'D2: {d1_2}, d3: {d1_3}')
                print(f'C2: {c1_2}, c3: {c1_3}')
                res = ref[search]
                return middle, (res[0]+dx, res[1]+dy)
middle, res = solve()

print('Part1:', middle)
print(f'Part2: {res[0]},{res[1]}')
