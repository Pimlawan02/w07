import math 

class Circle:
    def __init__(self, radius:float=1.0):
        self.__radius = radius
    
    @property
    def Radius(self) -> float:
        return self.__radius 
    
    @Radius.setter
    def Radius(self, radius:float):
        self.__radius = radius

    def area(self):
        return math.pi * pow(self.__radius, 2)
    
    def CircleInfo(self):
        return f"Radius: {self.__radius}, Area: {self.area()}"
    
class Cylinder:
    def __init__(self, radius:float=1.0, length:float=1.0):
        self.__radius = radius
        self.__length = length
    
    @property
    def Radius(self) ->float:
        return self.__radius

    @Radius.setter
    def Radius(self, radius:float):
        self.__radius = radius

    @property
    def Length(self) -> float:
        return self.__length
    
    @Length.setter
    def Length(self, length:float):
        self.__length = length
    
    def area(self):
        return 2 * math.pi * self.__radius * (self.__radius + self.__length)
    
    def volume(self):
        return self.area() * self.__length
    
    def CylinderInfo(self):
        return f"Radius: {self.__radius}, Length: {self.__length}, Area: {self.area()}, Volume: {self.volume()}"

class Rectangle:
    def __init__(self, width:float=1.0, height:float=1.0):
        self.__width = width
        self.__height = height
    
    @property
    def Width(self) -> float:
        return self.__width
    
    @Width.setter
    def Width(self, width:float):
        self.__width = width
    
    @property
    def Height(self) -> float:
        return self.__height

    @Height.setter
    def Height(self, height:float):
        self.__height = height
    
    def area(self):
        return self.__width * self.__height
    
    def RectangleInfo(self):
        return f"Width: {self.__width}, Height: {self.__height}, Area: {self.area()}"




print("Circle Class Test")
cir1 = Circle()
print(cir1.CircleInfo())
cir2 = Circle(2.5)
print(cir2.CircleInfo())

print("\nCylinder Class Test")
cyl1 = Cylinder()
print(cyl1.CylinderInfo())
cyl2 = Cylinder(2.5, 4)
print(cyl2.CylinderInfo())

print("\nRectangle Class Test")
rec1 = Rectangle()
print(rec1.RectangleInfo())
rec2 = Rectangle(2.5, 4)
print(rec2.RectangleInfo())