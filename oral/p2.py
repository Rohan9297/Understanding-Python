# Write a program that has a class Person with data members Name, Age 
# and Gender. Inherit a class Faculty with data members Designation 
# and Department from Person which also has a class Publications with 
# data members Number of research publications. Number of Books, 
# Number of Articles

class person:
    def __init__(self,name,age,gender) -> None:
        self.name=name
        self.age=age
        self.gender=gender
        print(" person details:")

    def show_information_of_person(self):
        print(f" Name:{self.name}\n Age:{self.age} \n Gender:{self.gender}")    

class faculty(person):
    def __init__(self, name, age, gender,Designation,Department) -> None:
        super().__init__(name, age, gender)
        self.Designation=Designation
        self.Department=Department
    def faculty_details(self):
        print(" Faculty details:")
        print(f" Designation:{self.Designation}\n Department:{self.Department}")
    def publication(self,research_publication,book,articles):
        print(f" Number of Research Publications:{research_publication}\nNumber of Books:{book}\nNumber of Articles:{articles}")

person1=faculty(name="rohan",age=21,gender="male",Designation="professor",Department="computer sceince")
person1.show_information_of_person()
person1.faculty_details()
person1.publication(research_publication=25,book=10,articles=2)

