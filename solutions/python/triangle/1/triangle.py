def is_triangle(sides):
    return sides[0]*sides[1]*sides[2]!=0 and sides[0]+sides[1]>sides[2] and sides[0]+sides[2]>sides[1] and sides[2]+sides[1]>sides[0]
def equilateral(sides):
    return sides[0]==sides[1] and  sides[2]==sides[1] and is_triangle(sides)

def isosceles(sides):
    return is_triangle(sides) and (sides[0]==sides[1] or sides[2]==sides[1] or sides[0]==sides[2])
    
def scalene(sides):
    return is_triangle(sides) and sides[0]!=sides[1] and sides[2]!=sides[1] and sides[0]!=sides[2]
