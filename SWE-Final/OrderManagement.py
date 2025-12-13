from Order import Order
from Kitchen import Kitchen
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from WaiterFacade import WaiterFacade

class OrderManagement:
    def __init__(self, kitchen: Kitchen):
        self.order_list = list()
        self.kitchen: Kitchen = kitchen

    def get_order_status(self):
        return self.status
    
    def push_order(self, kitchen: Kitchen, order: Order):
        # send to kitchen
        kitchen.get_order(order)
        
    # when order is ready
    def alert_waiter(self, waiter: 'WaiterFacade', order: Order):
        waiter.receive_alert(order)
    