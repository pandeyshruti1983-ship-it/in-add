class Animal:
    def __init__(self, name):
        self.name = name

    def walk(self):
        print(f"{self.name} is walking")

    def speak(self:)
        print(f"{self.name} is speaking")
    
class Dog(Animal):
    def __init__(self, name, breed)
        super().__init__(name)
        self.breed = breed

    def details(self):
        print(f"{self.name } is {self.breed}")



Dog = Animal("tommy")
Dog.sound()
Dog.walk()

