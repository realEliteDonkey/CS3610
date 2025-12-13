from Meal import *
from Order import Order, OrderStatus

class Kitchen:
    def __init__(self):
        self.order_list: list[Order] = list()
        self.available_meals = [Pasta(), Burger(), Pizza(), Soup()]
        self.ready_list: list[Order] = list()
        
    def prepare_meals(self):   
        # process pending orders (FIFO). pop from the front to avoid modifying during iteration
        while self.order_list:
            order = self.order_list.pop(0)
            order.status = OrderStatus.COOKING
            print("Cooking Order ID: ", order.id, ", Customer: ", order.client.name)
            for item in order.order_items:
                print(item.name, end=" ")
            order.status = OrderStatus.READY
            # move the processed Order object to ready_list for pickup
            self.ready_list.append(order)
            print()

    def get_order(self, order: Order):
        self.order_list.append(order)
        self.prepare_meals()