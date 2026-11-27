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
            
    def adduser(self):
        
        # Path to your existing XML file
        xml_file = "UserMasterList.xml"
        
        # Parse the existing XML
        tree = ET.parse(xml_file)
        root = tree.getroot()
        
        # Create a new element (node)
        new_node = ET.SubElement(root, "User")
        
        username = ET.SubElement(new_node, "username")
        username.text = self.username
        
        
        password = ET.SubElement(new_node, "password")
        password.text = self.password
        
        """root.append(new_node)"""
        
        # Write the modified XML back to the file
        tree.write(xml_file, encoding="utf-8", xml_declaration=True)
        
        print("New node added successfully.")
        
    
    def chkuser(self):
        for item in self.items_list:
            
            if (self.username == item["username"]):
                return 1
 
        return 0

            

