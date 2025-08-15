class User:
    def __init__(self,username,name, email) -> None:
# first step:- check the input and output of the problems :        
        self.username=username
        self.name=name
        self.email=email
    def __repr__(self) -> str:
        return f"username='{self.username}, name={self.name} , email={self.email}"
    def __str__(self) -> str:
        return self.__repr__()    
    def introduce_yourself(self,guest_name):
        print(f"hi {guest_name}, i am {self.name} contact me at {self.email}")    


class Userdatabase(User):
    def __init__(self, username, name, email) -> None:
        super().__init__(username, name, email)
        self.users=[]
    def insert(self,user):
        i=0 
        while i< len(self.users):
            if self.users[i].username>user.username:
                break
            i+=1
            self.users.insert(i,user)


    def find(self,username):
        for user in self.users:
            pass        
user1=User("john","JHON doe","john@gmail.com")
user3=User("rohan","ROhan","rohankoleakr66@gmail.com")
user2=User("john","JHON doe","john@gmail.com")
user4=User("rohan","ROhan","rohankoleakr66@gmail.com")
user5=User("john","JHON doe","john@gmail.com")
user6=User("rohan","ROhan","rohankoleakr66@gmail.com")
user1.introduce_yourself("david")
users=[user1,user2,user3,user4,user5]
# print(user3.__str__())
print(users)
