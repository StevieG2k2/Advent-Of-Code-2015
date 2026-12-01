from urllib.request import urlopen

nice = 0

with open('./input5.txt', 'r') as file:
    for line in file:
        xyx = False
        xx = False
        for i in range(len(line)-2):
            if line[i] == line[i+2]: xyx = True
        if not xyx: continue
        for i in range(1,len(line)-3):
            for j in range(i+2,len(line)-1):
                if line[i-1:i+1] == line[j-1:j+1]: 
                    xx = True
                    #print(line[i-1:i+1] + '  ' + line[j-1:j+1] + '  '+str(i)+' '+str(j))
        if xx:
            #print(line[:-1])
            nice += 1
print(nice)