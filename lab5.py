from enum import Enum
import math

class Colour(Enum):
    Red = 1
    Blue = 2
    Green = 3
    White = 4
    Black = 5

class Point:
    def __init__(self, x=0.0, y=0.0, colour=Colour.Red):
        self.__x = x
        self.__y = y
        self.__colour = colour

    def get_x(self):
        return self.__x

    def get_y(self):
        return self.__y

    def get_colour(self):
        return self.__colour

    def set_x(self, x):
        self.__x = x

    def set_y(self, y):
        self.__y = y

    def set_colour(self, colour):
        self.__colour = colour    

    def distance_to(self, other_point):
        return math.sqrt((self.__x - other_point.__x) ** 2 + (self.__y - other_point.__y) ** 2)

    def __str__(self):
         return f"Point(x={self.__x}, y={self.__y}, colour={self.__colour.name})"

    def __del__(self):
        print(f"Point ({self.__x}, {self.__y}) - deleted")

class Polynom:

    def __init__(self, points=None):
        if points is None:
            points = []
        self.__points = points

    def add_point(self, point):
        self.__points.append(point)

    def get_points(self):
        return self.__points   

    def perimeter(self):
        if len(self.__points) < 2:
            return 0
        p = 0
        for i in range(len(self.__points) - 1):
            p += self.__points[i].distance_to(self.__points[i + 1])
        
        p += self.__points[-1].distance_to(self.__points[0])
        return p 
    
    def longest_diagonal(self):
        max_len = 0
        point_pair = (None, None)
        for i in range(len(self.__points)):
            for j in range(i + 1, len(self.__points)):
                d = self.__points[i].distance_to(self.__points[j])
                if d > max_len:
                    max_len = d
                    point_pair = (self.__points[i], self.__points[j])
        return max_len, point_pair

    def sort_by_x(self):
        self.__points.sort(key=lambda p: p.get_x())

    def sort_by_y(self):
        self.__points.sort(key=lambda p: p.get_y())

    def print_points(self):
        for p in self.__points:
            print(p)

    def __str__(self):
        return f"Polynom with {len(self.__points)} points."

    def __del__(self):
        print("Polynom object deleted.")    

if __name__ == "__main__":


    A = Point(0, 0, Colour.Red)
    B = Point(4, 0, Colour.Green)
    C = Point(4, 5, Colour.Blue)
    D = Point(0, 5, Colour.White)

    
    poly = Polynom([A, B, C, D])

    print("Polygon:")
    poly.print_points()

    print(f"Perimeter: {poly.perimeter():.2f}")

    max_len, (p1, p2) = poly.longest_diagonal()
    print(f"The longest disgonal: {max_len:.2f} (між {p1} і {p2})")

    print("Sorted x:")
    poly.sort_by_x()
    poly.print_points()

    print("Sorted y:")
    poly.sort_by_y()
    poly.print_points()
          
