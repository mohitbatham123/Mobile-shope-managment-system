from Mobmngt import Mobilemngt


class login:
    def Admin_login(self):
        # Predefined username and password
        ADmin = "mohitbatham"
        passw = "pass123"

        # Get user input
        En_uname = input("Enter your username: ")
        En_pass = input("Enter your password: ")

        # Check if the entered credentials are correct
        if En_uname == ADmin and En_pass == passw:
            print("Login successful! Welcome ", ADmin)
            obj = Mobilemngt()
            ch = 0
            while ch != 6:
                print(
                    """
                    1. Add Mobile Product
                    2. Display Product Availability
                    3. Search Mobile Product
                    4. Delete Mobile 
                    5. Update Product
                    6. Exit"""
                )
                try:
                    ch = int(input("Enter Choice: "))
                except ValueError:
                    print("Please Enter valid Input")
                else:
                    if ch == 1:
                        obj.addproduct()
                    elif ch == 2:
                        obj.displayProduct()
                    elif ch == 3:
                        try:
                            id = int(input("Enter Model number To Search: "))
                        except ValueError:
                            print("Please Enter valid input")
                        else:
                            obj.search(id)
                    elif ch == 4:
                        try:
                            id = int(input("Enter Product ID to Delete: "))
                        except ValueError:
                            print("Please Enter valid inpute")
                        else:
                            obj.delete(id)
                    elif ch == 6:
                        print("Thank you sir you login")

                    else:
                        print("Please Enter valid choice in the above list")
            else:
                print()
        else:
            print("Login failed. Please check your username and password.")

    