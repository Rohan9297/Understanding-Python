class person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Gender: {self.gender}")

class faculty(person):
    def __init__(self,name, age, gender, designation, department):
        super().__init__(name, age, gender)
        self.designation = designation
        self.department = department
        self.publication = publication(0, 0, 0);
        
    def displayFaclty(self):
        self.display();
        print(f"Designation: ", self.designation)
        print(f"Department: ", self.department)
        self.publication.displayPublication();

class publication():
    def __init__(self, researchNumber, bookNumber, articleNumber):
        self.researchNumber = researchNumber
        self.bookNumber = bookNumber
        self.articleNumber = articleNumber
    
    def displayPublication(self):
        print("Publications: ")
        print(f"Number of research Publication: {self.researchNumber}")
        print(f"Number of Books: {self.bookNumber}")
        print(f"Number of Articles: {self.articleNumber}")


#Main 

teacher = faculty("Pratik", 20, "male", "Proffesor", "CSE")
teacher.publication.researchNumber = 15
teacher.publication.bookNumber = 3
teacher.publication.articleNumber = 3

teacher.displayFaclty();
# teacher.displayPublication();
  