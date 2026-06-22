from mobiles import Mobilemo

class Mobilemngt:

    def addproduct(self):
        try:
            product_id = int(input("Enter Product ID: "))
            mobilename = input("Enter Mobile name: ")
            price = int(input("Enter Price: "))
            stock = int(input("Enter Quantity: "))
        except ValueError:
            print("Please Enter valid Input")
        except TypeError:
            print("Please Enter valid Input")
        else:
            e = Mobilemo(product_id,mobilename, price,stock)
            fp = open("data.txt", "a")
            fp.write(str(e))
            fp.close()
    
    def displayProduct(self):
        with open("data.txt", "r") as fp:
            for e in fp:
                #    print(e)
                sep_text = e.split(',')
                print("Product Id: ",sep_text[0])
                print("Mobile name: ",sep_text[1])
                print("Price: ",sep_text[2])
                print("Stock: ",sep_text[3])
                print('----------')
    
    def search(self, product_id):
        with open('data.txt','r') as fp:
            for e in fp:
              try:
                e.index(str(product_id))
                print("Mobile in stock")
                break
              
              except ValueError:
                    pass
            else:
               print("Not stock available try few some days")   

    def delete(self, product_id):
        container = []
        found = False
        with open("data.txt", "r") as fp:
            for e in fp:
                sep_list = e.split(",")
                if(sep_list[0] == str(product_id)):
                   found=True
                   print("Deleted")
                else:
                    container.append(e)
        if(found ==True):      
            with open("data.txt", "w") as fp:
                for x in container:
                    fp.write(x)   
         
    def Add_to_C(self, product_id):
        with open('data.txt','r') as fp:
            for e in fp:
              try:
                e.index(str(product_id))
                ad = open("ADD_to_cart.txt", "w")
                ad.write(e)
                ad.close()
                break
              except ValueError:
                    pass
            else:
               print() 

    def Check_b(sefl):
        with open("ADD_to_cart.txt", "r") as fp:
            for e in fp:
                #    print(e)
                sep_text = e.split(',')
                print("Product Id: ",sep_text[0])
                print("Mobile name: ",sep_text[1])
                print("Price: ",sep_text[2])
                print("Stock: ",sep_text[3])
                print('----------')

          
    def Proceed_to_pay(self,product_id):
        with open("Add_to_cart.txt","r") as fp:
            total=0
            for e in fp:
                sep_text = e.split(',')
                cal=sep_text[2]
                total

        
    
    