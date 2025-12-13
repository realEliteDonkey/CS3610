
from enum import Enum
from typing import TYPE_CHECKING
from Meal import Meal

if TYPE_CHECKING:
    from Client import Client

class OrderStatus(Enum):
    PLACED = 1
    COOKING = 2
    READY = 3
    
class Order:
    order_id = 1
    def __init__(self, food_list, client: 'Client'):
        self.id = Order.order_id
        Order.order_id += 1
        self.client = client
        self.order_items: list[Meal] = food_list
        self.status: OrderStatus = OrderStatus.PLACED
        
    
    


