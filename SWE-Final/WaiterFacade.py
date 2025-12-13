from Kitchen import Kitchen
from Meal import Meal
from Order import Order, OrderStatus
from OrderManagement import OrderManagement
from Client import Client

class WaiterFacade: 
    def __init__(self):
        self.client_list: list[Client] = list()
        self.kitchen: Kitchen = Kitchen()
        self.order_management = OrderManagement(self.kitchen)
    
    def list_available_meals(self):
        print("Available meals are: ", end="")
        for meal in self.kitchen.available_meals:
            print(meal, end=" ")
        print()
    
    # place order
    def push_order(self, order: Order):
        self.kitchen.get_order(order)
        ready_orders = list(self.kitchen.ready_list)
        for o in ready_orders:
            if o.status == OrderStatus.READY:
                self.order_management.alert_waiter(self, o)
                # remove from ready_list so it's only served once
                try:
                    self.kitchen.ready_list.remove(o)
                except ValueError:
                    pass
    
    # get order
    def receive_alert(self, order: Order):
        served = None
        for client in self.client_list:
            if client.name == order.client.name:
                client.items = order
                if hasattr(client, 'receive'):
                    try:
                        client.receive(order.order_items)
                    except Exception:
                        pass
                served = client
                break
        if served is not None:
            print("\nGave client:", served.name, "their order containing:", order.order_items)
        else:
            print(f"No client matching order for {order.client.name}")
    
    def receive_order(self, list_meals: list, client: Client):
        order_items: list[Meal] = list()
        self.client_list.append(client)
        for meal_name in list_meals:
            matched = False
            for available in self.kitchen.available_meals:
                if getattr(available, 'name', None) == meal_name:
                    order_items.append(type(available)())
                    matched = True
                    break
            if not matched:
                print(f"Menu item not found: {meal_name}")

        order: Order = Order(order_items, client)
        self.push_order(order)
        order.status = OrderStatus.PLACED
        return order
        