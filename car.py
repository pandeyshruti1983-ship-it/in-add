from abc import ABC, abstractmethod

class Car(ABC):
    def __init__(self, brand, model, color,):
        self.brand = brand
        self.model = model
        self.color = color

    @abstractmethod
    def start(self):
        pass

class BMW(Car):
    def __init__(self, brand, color, model):
        super().__init__(brand, color, model)

    def start(self):
        print("BMW engine start!!")

    def details(self):
        print(f"{self.brand} {self.model} car is in {self.color}color")

class AUDI(Car):
    def __init__(self, brand, color, model):
        super().__init__(brand, color, model)

    def start(self):
       print("AUDI engine start!!")

    def details(self):
        print(f"{self.brand} {self.model} car is in {self.color}color")

car1 = BMW("BMW", "s-3", "black")

car2 = AUDI("AUDI", "01.01", "white")   