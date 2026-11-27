# -*- coding: utf-8 -*-
"""
Created on Sat Sep 20 14:50:15 2025

@author: abhay
"""

try:
  a = int(input("Enter a: "))
  b = int(input("Enter b: "))

  c= a/b
  
  if (c> 100):
      #raising the Exception Explicitely
      raise Exception("Result is greater than 100")

except ZeroDivisionError:
    print("The Divisior is Zero, Please check!!!")

except NameError as b:
    print(b)

#Else Block in case no exception is raised
else:
    print("a / b = %d" %c)

#Finally block for running the code at the end irrespective of exception state
finally:
    print("the Code block get Ended Here")