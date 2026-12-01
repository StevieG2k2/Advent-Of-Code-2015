#from urllib.request import urlopen
import hashlib

key = 'bgvyzdsv'
n = 1
i = 0

while(True):
    text = key + str(n)
    result = hashlib.md5(text.encode()).hexdigest()
    for char in result:
        if char != '0': break
        if i == 5: break
        i += 1
    if i == 5: break
    i = 0
    n += 1
print(result)
print(n)
