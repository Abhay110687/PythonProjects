# -*- coding: utf-8 -*-
"""
Created on Sat Nov 28 00:07:35 2026

@author: abhay
"""

import UserClass

usrobj = UserClass.User("anand@gmail.com","DEF@456")

usrobj.getuserlist()


if (usrobj.chkuser() == 0):
    usrobj.adduser()
else:
    print("User Already Exist")
"""

if (usrobj.userAuth() == 1):
    print("User Authentication Successfully")
else:
    print("User Authentication Failed")
    
"""