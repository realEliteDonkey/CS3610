from abc import ABC, abstractmethod
from typing import Type

class IProduct(ABC):
    
    @abstractmethod
    def __init__(self) -> None:
        pass
    
    @abstractmethod
    def get_price() -> int:
        pass
    
    @abstractmethod
    def get_description() -> str:
        pass
    
    

    

class Burger(IProduct):
    
    @abstractmethod
    def __init__(self) -> None:
        self._price = 0
        self._calories = 0
        self._descr = ""
        
    def get_price(self) -> int:
        return self._price
    
    def get_description(self) -> str:
        return self._descr
    

class Pizza(IProduct):
    
    @abstractmethod
    def __init__(self) -> None:
        self._price = 0
        self._calories = 0
        self._descr = ""
        self._size = "Small"
        
    def get_price(self) -> int:
        return self._price
    
    def get_description(self) -> str:
        return self._descr
    
    
class Noodles(IProduct):
    
    @abstractmethod
    def __init__(self) -> None:
        self._price = 0
        self._calories = 0
        self._descr = ""
        
    def get_price(self) -> int:
        return self._price
    
    def get_description(self) -> str:
        return self._descr
    

class VegNoodles(Noodles):

    def __init__(self, 
                 price: int = 0,
                 calories: int = 0, 
                 description: str = "veg noodles",  
                 ) -> None: 
        self._price = price
        self._calories = calories
        self._descr = description
        

class NonVegNoodles(Noodles):

    def __init__(self, 
                 price: int = 0,
                 calories: int = 0, 
                 description: str = "veg noodles",  
                 ) -> None: 
        self._price = price
        self._calories = calories
        self._descr = description
        
    def showVegNoodlesAdver(self) -> str:
        pass
    
    
    
class NonVegBurger(Burger):
    
    def __init__(self, 
                 price: int,
                 cals: int,
                 descr: str = "non-veg burger"):
        self._price = price
        self._calories = cals
        self._descr = descr
        

class VegBurger(Burger):
    
    def __init__(self, 
                 price: int,
                 cals: int,
                 descr: str = "veg burger"):
        self._price = price
        self._calories = cals
        self._descr = descr
        
    def showVegBurgerAdver(self) -> str:
        pass
    

class NonVegPizza(Pizza):
    
    def __init__(self, 
                 price: int,
                 cals: int,
                 descr: str = "non-veg pizza",
                 size: str = "medium"):
        self._price = price
        self._calories = cals
        self._descr = descr
        self._size = size
        

class VegPizza(Pizza):
    
    def __init__(self, 
                 price: int,
                 cals: int,
                 descr: str = "veg pizza",
                 size: str = "medium"):
        self._price = price
        self._calories = cals
        self._descr = descr
        self._size = size
        
    def showVegPizzaAdver(self) -> str:
        pass
    

class ProductFactory(ABC):
    
    @abstractmethod
    def create_burger(price: int, 
                      cals: int, 
                      descr: str) -> Burger:
        pass
    
    @abstractmethod
    def create_pizza(price: int, 
                      cals: int, 
                      descr: str) -> Pizza:
        pass
    
    @abstractmethod
    def create_noodles(price: int, 
                      cals: int, 
                      descr: str) -> Noodles:
        pass
    
    
class NonVegProductFactory(ProductFactory):
    
    def create_burger(self, price = 0, cals = 0, descr = "Non-Veg Burger") -> NonVegBurger:
        return NonVegBurger(price, cals, descr)
    
    def create_pizza(self, price = 0, cals = 0, descr = "Non-Veg Pizza", size = "Small") -> NonVegPizza:
        return NonVegPizza(price, cals, descr, size)
    
    def create_noodles(self, price = 0, cals = 0, descr = "Non-Veg Noodles") -> NonVegNoodles:
        return VegNoodles(price, cals, descr)
    
class VegProductFactory(ProductFactory):
    
    def create_burger(self, price = 0, cals = 0, descr = "Veg Burger") -> VegBurger:
        return VegBurger(price, cals, descr)
    
    def create_pizza(self, price = 0, cals = 0, descr = "Veg Pizza", size = "Medium") -> VegPizza:
        return VegPizza(price, cals, descr, size)
    
    def create_noodles(self, price = 0, cals = 0, descr = "Veg Noodles") -> VegNoodles:
        return NonVegNoodles(price, cals, descr)
    
class FoodApp:
    
    def __init__(self):
        self.vegFactory = VegProductFactory()
        self.nonVegFactory = NonVegProductFactory()
        self.availableNonVegProducts = [NonVegBurger, NonVegPizza, NonVegNoodles]
        self.availableVegProducts     = [VegBurger, VegNoodles, VegPizza]
        
    # prodNames = list<str>
    # returns list of Product objects
    def makeOrder(self, prodNames: list[type]) -> list[IProduct]:
        
        def createVegProduct(prodNames: type):
            if prodNames == VegBurger:
                return self.vegFactory.create_burger()
            elif prodNames == VegPizza:
                return self.vegFactory.create_pizza()
            elif prodNames == VegNoodles:
                return self.vegFactory.create_noodles()
            else:
                raise TypeError("Type doesn't exist")
            
        def createNonVegProduct(prodNames: type):
            if prodNames == NonVegBurger:
                return self.nonVegFactory.create_burger()
            elif prodNames == NonVegPizza:
                return self.nonVegFactory.create_pizza()
            elif prodNames == NonVegNoodles:
                return self.nonVegFactory.create_noodles()
            else:
                raise TypeError("Type doesn't exist")
        
        order = []
        for prod in prodNames:
            if prod not in self.availableVegProducts and prod not in self.availableNonVegProducts:
                raise TypeError("Product not of correct type")
            elif prod in self.availableVegProducts:
                order.append(createVegProduct(prod))
            elif prod in self.availableNonVegProducts:
                order.append(createNonVegProduct(prod))    
        return order
    
    
            
    def getOrderDescription(self, order: list) -> str:
        descr = "Order List:\n"
        if len(order) == 0:
            descr += "...\n"
            descr += "Empty Order\n"
            return descr
        
        for product in order:
            descr += f"{product.get_description()}\n"
            
        return descr
            
        
        
    
    
    
def main():
    pass
    food_app = FoodApp()
    
    # empty
    print("Empty Order:")
    empty_order = food_app.makeOrder([])
    food_app.getOrderDescription(empty_order)
    print(food_app.getOrderDescription(empty_order))
    
    # Non-empty
    print("Non-Empty Order:")
    full_order = food_app.makeOrder([VegBurger, NonVegPizza, NonVegNoodles, VegPizza])
    food_app.getOrderDescription(full_order)
    print(food_app.getOrderDescription(full_order))
    
main()
    

        