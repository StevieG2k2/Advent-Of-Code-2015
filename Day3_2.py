from urllib.request import urlopen

x = 0
y = 0
xr = 0
yr = 0
visited = {(0,0):1}
i = 0

with open('./input3.txt', 'r') as file:
    for line in file:
        for char in line:
            if i % 2 == 0:
                match char:
                    case '^':
                        x += 1
                    case 'v':
                        x -= 1
                    case '<':
                        y -= 1
                    case '>':
                        y +=1
                if (x,y) in visited.keys():
                    visited[(x,y)] += 1
                else:
                    visited[(x,y)] = 1
            else:
                    match char:
                        case '^':
                            xr += 1
                        case 'v':
                            xr -= 1
                        case '<':
                            yr -= 1
                        case '>':
                            yr +=1
                    if (xr,yr) in visited.keys():
                        visited[(xr,yr)] += 1
                    else:
                        visited[(xr,yr)] = 1
            i += 1
print(len(visited.keys()))
#print(visited)