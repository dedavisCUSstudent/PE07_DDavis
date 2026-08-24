import math
class Shape(): #Base class
    def __init__(self):
        pass

class Rectangle(Shape): #Child Class #1 for Rectangle shape
    def __init__(self):
        self.side_lengths = [5,4]  #x,y

    # task: return number of sides 
    def getEdges(self):
        return len(self.side_lengths) * 2

    # task: return computed perimeter
    def computePerimeter(self):
        return sum(self.side_lengths) * 2

    # task: return the area of the rectangle
    def computeArea(self):
        return self.side_lengths[0] * self.side_lengths[1]

class Triangle(Shape): #Child Class #2 for Triangle shape
    def __init__(self):
        self.side_lengths = [3, 6, 7] #3 sides

    # task: return number of sides
    def getEdges(self):
        return len(self.side_lengths)

    # task: return computed perimeter
    def computePerimeter(self):
        return sum(self.side_lengths)

    #task: return the area of the triange given 3 sides
    def computeArea(self):
         a = self.side_lengths[0]
         b = self.side_lengths[1]
         c = self.side_lengths[2]
         s = (a + b + c) / 2

         return math.sqrt(s * (s - a) * (s - b) *(s - c))



# creating objects for rectangle and triangle
r = Rectangle()
t = Triangle()

# calling its methods to print the # of sides, perimeter, and the area.
print(r.getEdges())
print(r.computePerimeter())
print(r.computeArea())

print(t.getEdges())
print(t.computePerimeter())
print(t.computeArea())
