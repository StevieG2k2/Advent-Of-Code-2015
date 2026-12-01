from urllib.request import urlopen

paper = 0
a = 0
b = 0
c = 0

with open('./input2.txt', 'r') as file:
    for line in file:
        dim = line.split('x')
        a = int(dim[0]) * int(dim[1])
        b = int(dim[1]) * int(dim[2])
        c = int(dim[2]) * int(dim[0])
        paper += min(a,b,c) + 2 * a + 2 * b + 2 * c
print(paper)