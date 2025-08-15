class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

class Faculty(Person):
    def __init__(self, name, age, gender, designation, department,nameme2):
        super().__init__(name, age, gender)
        self.designation = designation
        self.department = department
        self.name2=nameme2
      

class Publications(Faculty):
    def __init__(self, name,age,gender,designation,department, num_publications=0, num_books=0, num_articles=0,):
        super().__init__(self,name,age,gender,designation,department)
        self.num_publications = num_publications
        self.num_books = num_books
        self.num_articles = num_articles
    def dispaly_all_information_about_faculty(self):
        print("Name:", self.name)
        print("Designation:", self.designation)
        print("Department:", self.department)
        print("Publications:", self.num_publications)
        print("Books:", self.num_books)
        print("Articles:", self.num_articles)    

# Example usage
faculty_member = Publications("Dr. Smith", 45, "Male", "Professor", "Computer Science",10,5,3)
faculty_member.dispaly_all_information_about_faculty()


