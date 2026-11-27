# -*- coding: utf-8 -*-
"""
Created on Sat Sep 20 17:42:04 2025

@author: abhay
"""

import os


def readfile(f):
  try:
      file = open(f,"r")
    
  except:
      print("File Not found or is being open by someone")
    
  else:
      for line in file:
          print(line)
      file.close()

  finally:
      print("End of function")
      
def writefile():
  try:
      file = open("C:\\Users\\abhay\\OneDrive\\Documents\\Abhay\\Python\\NewText.txt","w")
    
  except:
      print("File is alreay present")
    
  else:
      str = ""
      while str.upper() != "Q":
          file.write("\n"+str)
          str = input("Press q for exit \n Enter Your Line: ")

  finally:
      file.close()
      
try:
  opt = int(input ("Enter 1: ReadFile \n 2: Write into a file \n 3: To delete a file \n Enter your Choice: "))

  print(opt)
  if opt == 1:
      filepath = input("Enter File Path with Extension: ")
      readfile(filepath)
  elif opt == 2:
      writefile()
  else:
      print("Still in progress")
      
except TypeError:
    print("Invalid Option")
    
except ValueError:
    print("Invalid Option")