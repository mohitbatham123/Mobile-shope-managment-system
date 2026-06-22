from Mobmngt import Mobilemngt
from Admin import login
from user import User
if(__name__ =="__main__"):
    print('''
            1.Admin
            2.User
            3.Exit''')
    a= int(input("Enter your choice for log in: "))
    obj=login()
    us=User()
    if a==1:
        obj.Admin_login()
    elif (a==2):
        us.User_login()
    else:
        print("Thank you for visiting my store")

   