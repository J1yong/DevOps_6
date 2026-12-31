class product():
    def __init__(self, id, name, price, stock):
        self.__id = id
        self.__name = name
        self.__price = price
        self.__stock = stock

    def get_id(self):
        return self.__id
    def get_name(self):
        return self.__name
    def get_price(self):
        return self.__price
    def get_stock(self):
        return self.__stock
    
    def todict(self):
        dict = {}
        dict["id"] = self.__id
        dict["name"] = self.__name
        dict["price"] = self.__price
        dict["stock"] = self.__stock
        return dict

    def update_stock(self, newstock):
        if newstock >= 0:
            self.__stock = newstock
            return self.__stock
        
    def display_info(self):
        print(f"ID: {self.__id}, Name: {self.__name}, Price: ${self.__price}, Stock: {self.__stock}")
    
