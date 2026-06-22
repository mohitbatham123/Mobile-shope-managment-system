class Mobilemo:
    def __init__(self, product_id, mobilename, price,stock):
        self.product_id=product_id
        self.mobilename = mobilename
        self.price = price
        self.stock=stock
    

    def __str__(self):
        return str(self.product_id)+","+self.mobilename +","+str(self.price)+","+str(self.stock)+","+"\n"