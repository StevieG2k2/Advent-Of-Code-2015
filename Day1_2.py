from urllib.request import urlopen

level = 0
pos = 0

with open('./input1.txt', 'r') as file:
    for line in file:
        for char in line:
            pos += 1
            if char == '(':
                level += 1
            if char == ')':
                level -= 1
            if level < 0:
                print(pos)
                break
#print(level)