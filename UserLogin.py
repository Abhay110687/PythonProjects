# -*- coding: utf-8 -*-
"""
Created on Sat Nov 28 00:07:35 2026

@author: abhay
"""

import UserClass

usrobj = UserClass.User("preeti@gmail.com","ABC123")

usrobj.getuserlist()

if (usrobj.userAuth() == 1):
    print("User Authentication Successfully")
else:
    print("User Authentication Failed")