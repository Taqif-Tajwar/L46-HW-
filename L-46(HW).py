class Square:
    def __init__(self):
        self.__fixedLength = 200
    
    def area(self):
        areaCal = self.__fixedLength**2
        print("Area of the square: {} sq.m.".format(areaCal))
    
    def length_update(self, length):
        self.__fixedLength = length

class Rectangle:
    def __init__(self):
        self.__fixedLength = 56
        self.__fixedBreadth = 78
    
    def area(self):
        areaCal = 2 * (self.__fixedLength + self.__fixedBreadth)
        print("Area of the rectangle: {} sq.m.".format(areaCal))
    
    def lengthBreadth_update(self, length, breadth):
        self.__fixedLength = length
        self.__fixedBreadth = breadth

class Parallelogram:
    def __init__(self):
        self.__fixedBase = 560
        self.__fixedHeight = 467
    
    def area(self):
        areaCal = self.__fixedBase * self.__fixedHeight
        print("Area of the parallelogram: {} sq.m.".format(areaCal))
    
    def baseHeight_update(self, base, height):
        self.__fixedBase = base
        self.__fixedHeight = height

class Triangle:
    def __init__(self):
        self.__fixedBase = 890
        self.__fixedHeight = 679
    
    def area(self):
        areaCal = (self.__fixedBase * self.__fixedHeight) / 2
        print("Area of the triangle: {} sq. m.".format(areaCal))
    
    def baseHeight_update(self, base, height):
        self.__fixedBase = base
        self.__fixedHeight = height

# Object creation
lsqu = Square()
lwrec = Rectangle()
bhpar = Parallelogram()
bhtri = Triangle()

print("Unchanged Areas: \n")
for unchanged_area in (lsqu, lwrec, bhpar, bhtri):
    unchanged_area.area()
print("\n \n")

# Attempting to change the private values directly
lsqu.__fixedLength = 300

lwrec.__fixedLength = 345
lwrec.__fixedBreadth = 543

bhpar.__fixedBase = 500
bhpar.__fixedHeight = 1000

bhtri.__fixedBase = 204
bhtri.__fixedHeight = 300

print("Attempting to change the areas directly: \n")
for attemptingToChangeDirectly in (lsqu, lwrec, bhpar, bhtri):
    attemptingToChangeDirectly.area()
print("\n \n")

# Attempting to change the private values using methods
lsqu.length_update(300)

lwrec.lengthBreadth_update(345, 543)

bhpar.baseHeight_update(500, 1000)

bhtri.baseHeight_update(204, 300)

print("Attempting to change the areas using methods: \n")
for attemptingToChangeIndirectly in (lsqu, lwrec, bhpar, bhtri):
    attemptingToChangeIndirectly.area()
print("\n \n")