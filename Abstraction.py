from abc import ABC, abstractmethod


class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass
    
    @abstractmethod
    def move(self):
        pass
    
class Dog(Animal):
    def make_sound(self):
        print("Dog says : Ghew Ghew!!")
        
    def move(self):
        print("Dog is running")
        
class Bird(Animal):
    def make_sound(self):
        print("Bird says : Tweet Tweet!!")
    
    def move(self):
        print("Bird is flying")


print("===Simple Abstraction===")
my_dog = Dog()
my_bird = Bird()

my_dog.make_sound()
my_bird.move()

my_bird.make_sound()
my_dog.move()