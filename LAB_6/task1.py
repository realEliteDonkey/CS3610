from abc import ABC, abstractmethod
from typing import Type


class Animal(ABC):
    @abstractmethod
    def SAY_SOMETHING(self) -> str:
        pass
    
class Lion(Animal):
    def SAY_SOMETHING(self):
        return "ROAR"
    
class Elephant(Animal):
    def SAY_SOMETHING(self):
        return "TRUMPET"
    
class Penguin(Animal):
    def SAY_SOMETHING(self):
        return "CHIRP"
    
class WhiteBear(Animal):
    def SAY_SOMETHING(self):
        return "ERRR"
    
class GrizzlyBear(Animal):
    def SAY_SOMETHING(self):
        return "GRRR"
    
class Moose(Animal):
    def SAY_SOMETHING(self):
        return "BELLOW"
    
class Zoo(ABC):
    
    @abstractmethod
    def __init__(self, ouritinerary: str) -> None:
        self._animals = list()
        self._ouritinerary = ouritinerary
        
    @abstractmethod
    def create_animals():
        pass
    
    def askEachAnimalToSaySomething(self) -> None:
        for animal in self.animals:
            print(animal.SAY_SOMETHING())
            
    def startVisit(self):
        print(self.ouritinerary)
        self.askEachAnimalToSaySomething()
    

class Animals_Factory():
    def __init__(self, animals: list[type]):
        self.animals = animals
        
    def get_animals(self):
        return self.animals
        
    def create_animals(self, animalType: type) -> Animal:
        if animalType not in self.animals:
            raise TypeError("Input arg type does not exist in Animals")
        else:
            return animalType()
        
    
    
class Toronto_Zoo(Zoo):
    def __init__(self, ouritinerary: str):
        super().__init__(ouritinerary)
        self.animals = list()
        self.ouritinerary = ouritinerary
    
    def create_animals(self) -> None:
        animals = [Lion, Elephant, Penguin, WhiteBear]
        calgAnimalFactory = Animals_Factory(animals)
        
        for animal in calgAnimalFactory.get_animals():
            self.animals.append(calgAnimalFactory.create(animal)) 
    
class Calgary_Zoo(Zoo):
    def __init__(self, ouritinerary: str):
        super().__init__(ouritinerary)
        self.animals = list()
        self.ouritinerary = ouritinerary
        
    def create_animals(self) -> None:
        animals = [GrizzlyBear, Moose, Penguin]
        calgAnimalFactory = Animals_Factory(animals)
        
        for animal in calgAnimalFactory.get_animals():
            self.animals.append(calgAnimalFactory.create(animal))
    
def main():
    torontoItinerary = "Welcome to the Toronto Zoo! Out Itinerary: 1) African Savanna. 2) Tundra Trek"
    calgaryItinerary = "Welcome to the Toronto Zoo! Our Itinerary: 1) Penguin Plunge. 2) Wild Canad" 

    torontoZoo = Toronto_Zoo(torontoItinerary)
    calgaryZoo = Calgary_Zoo(calgaryItinerary)
    
    print("~ TORONTO ZOO ~")
    torontoZoo.create_animals()
    torontoZoo.startVisit()
    print("-" * 10)
    
    print("\n~ CALGARY ZOO ~")
    calgaryZoo.create_animals()
    calgaryZoo.startVisit()
    print("-" * 10)
main()