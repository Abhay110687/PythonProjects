# -*- coding: utf-8 -*-
"""
Created on Wed Jul 23 21:27:46 2025

@author: abhay
"""
import requests

response = requests.get("https://holidays.abstractapi.com/v1/?api_key=0f06b615368a41e48b8567812050470b&country=IN&year=2025&month=08&day=15")

if(response.status_code == 200 and len(response.content) <= 2):
    print('No Holiday')
elif(response.status_code == 500):
    print('Internal Server Error')
elif(response.status_code == 400):
    print('BAD Request')
else:
    print(response.content)
