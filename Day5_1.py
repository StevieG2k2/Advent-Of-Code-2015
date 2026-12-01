from urllib.request import urlopen

vowel = ['a','e','i','o','u']
nice = 0

with open('./input5.txt', 'r') as file:
    for line in file:
        vowelcount = 0
        double = False
        if line.find('ab') > -1: continue
        if line.find('cd') > -1: continue
        if line.find('pq') > -1: continue
        if line.find('xy') > -1: continue
        for v in vowel:
            vowelcount += line.count(v)
        if vowelcount < 3: continue
        for i in range(len(line)-1):
            if line[i] == line[i+1]: double = True
        if double:
            nice += 1
print(nice)