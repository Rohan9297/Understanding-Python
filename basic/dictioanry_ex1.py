student_grade={}
student_marks={
    "rohan":35,"devraj":45,"prathmesh":55,"shashank":65,"dhanraj":75
}
for student in student_marks:
   marks=student_marks[student]
   if marks>=90:
       student_grade[student]="A+"
   elif marks>=80:
      student_grade[student]="B+"
   elif marks>=60:
      student_grade[student]="C+"
   elif marks>=50:
      student_grade[student]="D+"
   elif marks>=40:
      student_grade[student]="E+"
   else:
      student_grade[student]="F"
print(student_grade)      