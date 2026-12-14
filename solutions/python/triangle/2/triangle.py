def is_triangle(f):
    def inner(sides):
        return sum(sides)>2*max(sides) and f(sides)
    return inner

@is_triangle
def equilateral(sides):
    return sides[0]==sides[1] and  sides[2]==sides[1]
@is_triangle
def isosceles(sides):
    return (sides[0]==sides[1] or sides[2]==sides[1] or sides[0]==sides[2])
@is_triangle 
def scalene(sides):
    return sides[0]!=sides[1] and sides[2]!=sides[1] and sides[0]!=sides[2]
