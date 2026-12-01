from urllib.request import urlopen

paper = 0
a = 0
b = 0
c = 0

with open('./input2.txt', 'r') as file:
    for line in file:
        dim = line.split('x')
        a = int(dim[0])
        b = int(dim[1])
        c = int(dim[2])
        if max(a,b,c) == a:
            paper += a*b*c + 2 * b + 2 * c
            continue
        if max(a,b,c) == b:
            paper += a*b*c + 2 * a + 2 * c
            continue
        if max(a,b,c) == c:
            paper += a*b*c + 2 * a + 2 * b
            continue
print(paper)