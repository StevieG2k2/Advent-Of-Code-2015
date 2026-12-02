from urllib.request import urlopen

grid = [[False for i in range(1000)]for j in range(1000)]
on = 0

with open('./input6.txt', 'r') as file:
    for line in file:
        instructions = line.split(' ')
        if len(instructions) == 4:
            start = instructions[1].strip().split(',')
            end = instructions[3].strip().split(',')
            for i in range(int(start[0])-1, int(end[0])):
                for j in range(int(start[1])-1, int(end[1])):
                    if grid[i][j]:
                        grid[i][j] = False
                        on -= 1
                    else:
                        grid[i][j] = True
                        on += 1
        else:
            start = instructions[2].strip().split(',')
            end = instructions[4].strip().split(',')
            for i in range(int(start[0])-1, int(end[0])):
                for j in range(int(start[1])-1, int(end[1])):
                    if instructions[1] == 'off':
                        if grid[i][j]:
                            on -= 1
                        grid[i][j] = False
                    else:
                        if not grid[i][j]:
                            on += 1
                        grid[i][j] = True
print(on)