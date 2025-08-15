# # "self" is keywrd which bind to attribute to the argument recieved 
# class student:
#     marks=34
#     def __init__(self,subject,jenney,) -> None:
#         self.subject=subject
#         self.instrucors=jenney
# student1=student("python","teacher")
# print(student1.subject)
# print(student1.instrucors)

class instructor:
    followers=0
    def __init__(self,name,address) -> None:

        self.name=name
        self.patta=address
        self.followers=0
        # this wiil accept as string in asubject name
    def display(self,subject):
        print(f"hi i am   {self.name} your instructor and i teach  {subject}")

    def update_follwer(self,follwer_name):
        self.followers+=1
        # return  follwer_name
    
instructor1=instructor("tamboli","mumbai")        
print(instructor1.name)
print(instructor1.patta)
instructor1.display("python")
instructor1.update_follwer("rohan")
print(instructor1.followers)
instructor2=instructor("sagre","pargao")
print(instructor2.name)
print(instructor2.patta)

