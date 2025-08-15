# calculate the area of ciracle using the oop

class area:
    pi=3.14
    def __init__(self,radius=6) -> None:
        self.r=radius
        self.area=radius*self.pi
    def circumferance(self):
        return 2 * self.pi * self.r
    def AREA_of_rectangle(self,length=6,breadth=4):
        return length*breadth

area1=area()   
print(area1.r)
print(area1.circumferance())
print(f"area of circle is {area1.area}")
area2=area()
print(area2.AREA_of_rectangle())
