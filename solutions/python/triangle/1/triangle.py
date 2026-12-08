def equilateral(sides):
    a,b,c = sides
    
    if sm(a,b,c):
        if a==b and b==c and c==a:
            return True
    return False

def isosceles(sides):
    a,b,c = sides
    if sm(a,b,c):
        if a==b or  b==c or c==a:
            return True
    return False

def scalene(sides):
    a,b,c = sides
    if sm(a,b,c):
        if a!=b and b!=c and c!=a:
            return True
    return False

def sum_of_two_sides_greater_than_the_third_side(a,b,c):
    if a+b>c:
        if a+c>b:
            if b+c>a:
                return True
    return False
sm = sum_of_two_sides_greater_than_the_third_side