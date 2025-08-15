class human:
    def __init__(self,name,language) -> None:
        self.name=name
        self.habitant=2
        self.language=language
        
    def eat(self):
        print("we can eat")
    def work(self):
        print("we are in human class")

class male:
    def __init__(self,name) -> None:
        self.Name=name
    def flirt(self):
        print("men also flirt")
    def work(self):
       print("we are in the male class")
  


class boy(human,male):
    def __init__(self,name,language) -> None:
        human.__init__(self,name,language,)  # this is known as the mro i.e to access the attribute by oreder here first 
        male.__init__(self,name)# this one is second ine 
    def sleep(self):
        print("we can sleep")
    # def work(self):
    #     print("we are in boy class")
    def dispaly(self):
      print(f"hi am {self.name} and i am working on the {self.language}  ")
      return self

boy_1=boy(1,name="rahul",language="python")
print(boy_1.Name)
print(boy_1.language)
print(boy_1.dispaly())

