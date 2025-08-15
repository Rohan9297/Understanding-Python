# Abstraction:-is just show the functionality(result) and hidding the bhinde the working or hide bacground working
# abstraction also generalisation si to hide the thing 


# abstraction is at design level not an actual coding level 
# this shows the which function  is show to the user and which is hide from the user 

# just another day
# python does'nt support the abstraction  but we can acheive this by using the abc(absract base classes)
from abstract_1 import vehicle

class Bike(vehicle):
    def __init__(self, n,color) -> None:
        super().__init__(n)
        self.color=color
    def start(self):
        print("start with kikc")

class Scooty(vehicle):
    def __init__(self, n) -> None:
        super().__init__(n)
    def start(self):
        print("start with starter")  

class Car(vehicle):
    def __init__(self, n) -> None:
        super().__init__(n)
        self.no_of_gear=6
    def start(self):
        print("start by pushing ")              

