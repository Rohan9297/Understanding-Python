class Animal(object):
    def __init__(self,name,species) -> None:
        self.name=name
        self.species=species
    def make_sound(self):
        return f"{self.name} make sound"
    
class lion(Animal):
    def __init__(self, name, species) -> None:
        super().__init__(name, species)
    def make_sound(self):
        return f"{self.name},roar"

class bird(Animal):
    def __init__(self, name, species) -> None:
        super().__init__(name, species)
    def make_sound(self):
        return f"{self.name} chirps"
    def fly(self):
        return "True"       
        
annimal=bird("crow","bird")
annimal.fly()
print(annimal.make_sound())
animal_2=lion("lion","animal")
print(animal_2.make_sound())

