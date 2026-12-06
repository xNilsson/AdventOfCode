print(chr(27)+'[2j')
print('\033c')
f = open('04.test', 'r')
f = open('04.input', 'r')
lines = [x.strip() for x in f.readlines()]
from collections import defaultdict

lines = [''.join(lines)]

tot = 0
for line in lines:
    #print(f'-- Line: {line}')
    s = 1
    while s <= len(line):
        pattern = defaultdict(lambda: '?')
        #print(f'Line: {line}, width = {s}, {pattern}')
        works = True
        idx = 0
        while idx < len(line): 
            ch = line[idx]
            p = pattern[idx%s]
            #print(ch, p, f' - Line: {line} -> {pattern}')

            if ch == p:
                pattern[idx%s] = ch
            elif ch != '?' and p != '?':
                works=False
                break
            elif p == '?':
                pattern[idx%s] = ch
            #else:
            #    print('WIERD', s, idx, '=', p, ch)
            idx+=1
        if works:
            #print('WORKS:', s)
            print(f'-- Line: {line} ->', s)
            tot += s
            break
        s+=1

print('part1:', tot)

        
    

