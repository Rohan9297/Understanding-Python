from abc import ABC,abstractmethod
class vehicle(ABC):
    def __init__(self,n) -> None:
        self.no_of_tyres=n
    @abstractmethod    
    def start(self):
        pass
    def dispaly(self):
        print("hello from the vehicle")