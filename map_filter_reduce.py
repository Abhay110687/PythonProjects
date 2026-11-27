# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

from functools import reduce

def fil(a):
    if (a> 5):
        return a

number = (3,4,5,6,7,8,9)
print(list(map(lambda a: a+a,number)))

print(list(filter(fil,number)))

print(reduce(lambda a,b: a*b,number))