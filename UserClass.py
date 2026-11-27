# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 23:34:45 2026

@author: abhay

Git Hub Profile: https://github.com/Abhay110687/PythonProjects

This file will add a class in Python

"""

import xml.etree.ElementTree as ET

class User:
    username = ""
    password = ""
    items_list = []
    
    def __init__(self,username,password):
        self.username = username
        self.password = password
        
    def userAuth(self):
        for item in self.items_list:
            """print(item["username"])"""
            
            if (self.username == item["username"] and self.password == item["password"]):
                return 1
 
        return 0
        
        """       
        if (self.username == "abhay110687@gmail.com" and self.password == "Abhay@110687"):
            print("User Authenticated Successfully")
        else:
            print("User Authentication Failed")
        """
            
    def getuserlist(self):
        # Step 1: Parse the XML file
        tree = ET.parse('UserMasterList.xml')
        root = tree.getroot()
        
        # Step 3: Iterate over all <item> elements
        for item in root.findall('User'):
            # Create a dictionary for each item
            item_data = {
                'username': item.find('username').text,
                'password': item.find('password').text
            }
            # Append to the list
            self.items_list.append(item_data)

            

