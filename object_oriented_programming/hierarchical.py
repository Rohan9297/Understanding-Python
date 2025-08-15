class University(object):
    def __init__(self,university_name) -> None:
        self.university_name=university_name

    def show_details(self):
        print(f"the name of the university is {self.university_name}")    


class Course(University):
    def __init__(self, university_name,course_name) -> None:
        super().__init__(university_name)           
        self.course_name=course_name
    def show_details(self):
      super().show_details()    
      print(f"course name is the {self.course_name}")


class Branch(University):
    def __init__(self, university_name,branch_name) -> None:
        super().__init__(university_name)  
        self.branch_name=branch_name
    def show_details(self):
        super().show_details()    
        print(f"you have selected the branch {self.branch_name}")      

class Student(Course,Branch):
    def __init__(self, university_name, course_name,student_id) -> None:
        super().__init__(university_name, course_name)  
        self.student_id=student_id
    def show_details(self):
         super().show_details()      
         print(F"student have id number is {self.student_id}")


class Faculty(Branch):
    def __init__(self, university_name, branch_name,subject_name) -> None:
        super().__init__(university_name, branch_name)
        self.subject_name=subject_name
    def show_details(self):
         super().show_details()            
         print(f"faculty is belong {self.university_name} and {self.branch_name} where it assigned the  {self.subject_name} for teaching")


sir=Faculty("warana university","CSE","python")
print(sir.show_details())