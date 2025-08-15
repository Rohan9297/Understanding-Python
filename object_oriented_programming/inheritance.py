class human:
    def __init__(self) -> None:
        pass
    def eat(self):
        print("we can eat")
    def work(self):
        print("we can work")
class male(human):
    
    def flirt(self):
        print("male can flirt")
    def work(self):
        super().work()
        print("i can also code")


male_1=male()
print(male_1.flirt())
male_2=male()
print(male_2.eat())
print(male_1.work())
