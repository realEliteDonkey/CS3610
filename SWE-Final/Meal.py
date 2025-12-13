from abc import ABC, abstractmethod

class Meal(ABC):
    @abstractmethod
    def __init__(self):
        pass
    
    @abstractmethod
    def __repr__(self):
        pass

class Pasta(Meal):
    def __init__(self):
        self.name = "Pasta"
        
    def __repr__(self):
        return f"Pasta"
        
class Burger(Meal):
    def __init__(self):
        self.name = "Burger"
        
    def __repr__(self):
        return f"Burger"
        
class Pizza(Meal):
    def __init__(self):
        self.name = "Pizza"
        
    def __repr__(self):
        return f"Pizza"
        
class Soup(Meal):
    def __init__(self):
        self.name = "Soup"
        
    def __repr__(self):
        return f"Soup"