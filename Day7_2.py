from urllib.request import urlopen
import numpy as np

kabli = {}
kabli2 = {}

def find(kabl):
    ukaz = kabli[kabl]
    match len(ukaz):
        case 1:
            if ukaz[0].isdigit():
                kabli[kabl] = [ukaz[0]]
            else:
                kabli[kabl] = [find(ukaz[0])]
        case 2:
            if ukaz[1].isdigit():
                kabli[kabl] = [str(~ int(ukaz[1]))]
            else:
                kabli[kabl] = [str(~ int(find(ukaz[1])))]
        case 3:
            match ukaz[1]:
                case 'AND':
                    if ukaz[0].isdigit() and ukaz[2].isdigit():
                        kabli[kabl] = [str(int(ukaz[0]) & int(ukaz[2]))]
                    if (not ukaz[0].isdigit()) and (not ukaz[2].isdigit()):
                        kabli[kabl] = [str(int(find(ukaz[0])) & int(find(ukaz[2])))]
                    if (not ukaz[0].isdigit()) and ukaz[2].isdigit():
                        kabli[kabl] = [str(int(find(ukaz[0])) & int(ukaz[2]))]
                    if ukaz[0].isdigit() and (not ukaz[2].isdigit()):
                        kabli[kabl] = [str(int(ukaz[0]) & int(find(ukaz[2])))]
                case 'OR':
                    if ukaz[0].isdigit() and ukaz[2].isdigit():
                        ored = [str(int(ukaz[0]) | int(ukaz[2]))]
                    if (not ukaz[0].isdigit()) and (not ukaz[2].isdigit()):
                        ored = [str(int(find(ukaz[0])) | int(find(ukaz[2])))]
                    if (not ukaz[0].isdigit()) and ukaz[2].isdigit():
                        ored = [str(int(find(ukaz[0])) | int(ukaz[2]))]
                    if ukaz[0].isdigit() and (not ukaz[2].isdigit()):
                        ored = [str(int(ukaz[0]) | int(find(ukaz[2])))]
                    kabli[kabl] = ored
                case 'LSHIFT':
                    kabli[kabl] = [str(int(find(ukaz[0])) << int(ukaz[2]))]
                case 'RSHIFT':
                    kabli[kabl] = [str(int(find(ukaz[0])) >> int(ukaz[2]))]
    return kabli[kabl][0]

with open('./input7.txt', 'r') as file:
    for line in file:
        ukaz = line.strip().split(' ')
        kabli[ukaz[len(ukaz)-1]] = ukaz[:-2]
        kabli2[ukaz[len(ukaz)-1]] = ukaz[:-2]
kabli2['b'] = [find('a')]
kabli = kabli2
print(find('a'))
        