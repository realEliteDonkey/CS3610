from abc import ABC, abstractmethod
from Client import *
from WaiterFacade import WaiterFacade

def main(): 
    pass
    client1 = Client("Kaile")
    client2 = Client("Shaymus")
    waiter = WaiterFacade()
    waiter.list_available_meals()
    
    waiter.receive_order(["Pizza", "Soup"], client1)
    waiter.receive_order(["Pasta", "Burger"], client2)
    




main()