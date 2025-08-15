# school mangement system 

class Person(object):
    def __init__(self,name,age) -> None:
        self.name=name
        self.age=age

    def show_details(self):
        return f"{self.name} has a age {self.age}"
    
class Student(Person):
    def __init__(self, name, age,std_id,*grades,) -> None:
        super().__init__(name, age)

        self.std_id=std_id
        self.grades=grades

    def calculate_avg(self):
        total_number_of_sem=len(self.grades)
        if total_number_of_sem==0:
             return 0
        avearage_grade=sum(self.grades)/total_number_of_sem
        return avearage_grade

    def enroll_in_course(self):
          pass
                
    def show_details(self):
         base_details=super().show_details()
         average_grade=self.calculate_avg()        
         return f"{base_details}\n student id:{self.std_id}\n average marks student {average_grade}"
    
class Teacher(Person):
    def __init__(self, name, age,employee_id,subject) -> None:
            super().__init__(name, age)
            self.employee_id=employee_id
            self.subject=subject

    def show_details(self):
            super().show_details()    
            return f"{self.name} which have {self.age} and her employee id is{self.employee_id} and he has exeprt in{self.subject} "
        

class Staff(Person):
    def __init__(self, name, age,job_title ,) -> None:
          super().__init__(name, age)
          self.job_title =job_title 

    def show_details(self):
          super().show_details() 
          return f"{self.name} is an {self.job_title}"
    

class Course(Student):
     def __init__(self, name, age, std_id, *grades,course_name,course_code,teacher_assigned) -> None:
          super().__init__(name, age, std_id, *grades)
          self.course_name=course_name
          self.course_code=course_code
          self.teacher_assigned=teacher_assigned
        
     def show_details(self):
          super().show_details()
          return f"{self.name},is enrrooled for the course {self.course_name},and for this course teacheer is assigned is {self.teacher_assigned}"

          

# staff1=Staff("rohan",34,"asssistant engineer")
# print(staff1.show_details())
name_of_student=input("enter name of student :")
age_of_student=int(input("enter age of the student:"))
id_of_student=input("enter  identification number of the student:")
grades_of_student_in_a_sem=input("enter  grades or marks of the student  of the student:")
student1=Student(name_of_student,age_of_student,id_of_student,grades_of_student_in_a_sem)
student1=Course(name_of_student,age_of_student,id_of_student,grades_of_student_in_a_sem,course_name="java",course_code="2012",teacher_assigned="jadhav")
print(student1.show_details())