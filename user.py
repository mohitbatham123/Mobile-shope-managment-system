from Mobmngt import Mobilemngt
class User:
    def User_login(self):
            # Predefined username and password
            uname = "user123"
            passw = "pass123"

            # Get user input
            enusern = input("Enter your username: ")
            enpass = input("Enter your password: ")

            # Check if the entered credentials are correct
            if (enusern == uname and enpass == passw):
                print("Login successful! Welcome ",uname)
                ch = 0
                while ch != 6:
                    print(
                        """
                                1. Search Mobile Product
                                2. Display Product Availability
                                3. Add to cart 
                                4. Check busket
                                4. Exit"""
                    )
                    obji = Mobilemngt()
                    try:
                        d = int(input("Enter your choice"))
                    except ValueError():
                        print("please Enter valid choice")
                    else:
                        if d == 1:
                            id = int(input("Enter Product ID To Search: "))
                            obji.search(id)
                        elif d == 2:
                            obji.displayProduct()

                        elif d == 3:
                            obji.displayProduct()
                            id = int(input("Enter Product ID you want to buy "))
                            obji.Add_to_C(id)
                        elif d == 4:
                            obji.Check_b()
                        else:
                            print("Thank you visiting my store")
                else:
                    print()
            else:
                print("Login failed. Please check your username and password.")
