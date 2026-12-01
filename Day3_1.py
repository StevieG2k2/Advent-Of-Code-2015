from urllib.request import urlopen

x = 0
y = 0
visited = {(0,0):1}

with open('./input3.txt', 'r') as file:
    for line in file:
        for char in line:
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
print(len(visited.keys()))
#print(visited)