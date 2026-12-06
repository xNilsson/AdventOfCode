print(chr(27)+'[2j')
print('\033c')
f = open('03.input', 'r')
lines = [x.strip() for x in f.readlines()]
real_lines = '\n'.join(lines)

def get_points(lines):
    points = set()
    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            if c == '#':
                points.add((x,y))
    return points

def find_squares(lines):
    row_count, col_count = len(lines), len(lines[0])
    part1, part2 = set(), set()
    points = get_points(lines)
    for top_left in points:
        x,y = top_left
        square_width = 1
        while (square_width < col_count) and (square_width < row_count):
            dx = square_width
            dy = 0
            while dx >= 0:
                top_right = (dx+x,dy+y)
                bottom_left = (x-dy,y+dx)
                bottom_right = ((dx-dy)+x,(dx+dy)+y)

                if top_right in points and bottom_left in points and bottom_right in points:
                    square = [top_left,top_right,bottom_left,bottom_right]
                    square.sort()
                    part2.add(tuple(square))
                    if dy == 0:
                        part1.add(tuple(square))
                dx -= 1
                dy += 1

            square_width += 1

    return len(part1), len(part2) 

def part2(lines, expect):
    lines = lines.strip().split('\n')
    print('-'*20, expect, '-'*20)
    part1, part2 = find_squares(lines)
    print('Part1:', part1)
    print('Part2:', part2)
    if part2 != expect:
        print(f'FAIL: expected {expect} but got {part2}')
    else:
        print(f'SUCCESS: Got {part2} squares')

#part2('''
##...#
#.....
#.....
#.....
##...#
#''', 1)
#
#
#part2('''
#.#...
#....#
#.....
##....
#...#.
#''', 1)
#
#part2('''
########
########
########
########
########
########
########
#''', 196)


part2(real_lines, 2072)
