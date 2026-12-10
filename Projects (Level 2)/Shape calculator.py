#Square
def square_perimeter():
    while True:
        try:
            side=float(input("Enter the side length: "))
            break
        except:
            ValueError
            print("Enter a valid value")
    perimeter = side * 4
    print("The perimeter of the square =", perimeter)

def square_area():
    which_way=input("Which way do you want to calculate it\n1.diagonals\n2.sides\n")
    if which_way=="1":
        while True:
            try:
                diagonal_1=float(input("Enter the diagonal length: "))
                break
            except:
                ValueError
                print("Enter a valid value")
        Area_diagonal=0.5*diagonal_1**2
        print("The area of the square",Area_diagonal)
    elif which_way=="2":
        while True:
            try:
                side=float(input("Enter the side length: "))
                break
            except:
                ValueError
                print("Enter a valid value")
        area_side= side ** 2
        print("The area of the square =", area_side)
    else:
        print("Enter a valid answer")
#Rectangle
def rectangle_perimeter():
    while True:
        try:
            length=float(input("Enter the length: "))
            break
        except:
            ValueError
            print("Enter a valid value")
    while True:
        try:
            width=float(input("Enter the width: "))
            break
        except:
            ValueError
            print("Enter a valid value")
    perimeter = (length + width) * 2
    print("The perimeter of the rectangle =", perimeter)

def rectangle_area():
    which_way=input("Which way do you want to calculate it\n1.Diagonal\n2.Side\n")
    if which_way=="1":
        while True:
            try:
                diagonal1=float(input("Enter the first diagonal length: "))
                break
            except:
                ValueError
                print("Enter a valid value")
        while True:
            try:
                diagonal2=float(input("Enter the second diagonal length: "))
                break
            except:
                ValueError
                print("Enter a valid value")
        Area_diagonal=0.5*diagonal1*diagonal2
        print("The area of the rectangle=",Area_diagonal)
    elif which_way=="2":
        while True:
            try:
                length=float(input("Enter the length: "))
                break
            except:
                ValueError
                print("Enter a valid answer")
        while True:
            try:
                width=float(input("Enter the width: "))
                break
            except:
                ValueError
                print("Enter a valid value")
        area_side = length * width
        print("The area of the rectangle =", area_side)
    else:
        print("Enter a valid answer")
#Circle
def circle_perimeter():
    while True:
        try:
            radius=float(input("Enter the radius: "))
            break
        except:
            ValueError
            print("Enter a valid value")
    perimeter = 2 * 3.14 * radius
    print("The perimeter of the circle =", perimeter)

def circle_area():
    while True:
        try:
            radius=float(input("Enter the radius: "))
            break
        except:
            ValueError
            print("Enter a valid value")
    area = 3.14 * radius ** 2
    print("The area of the circle =", area)
#Triangle
def triangle_perimeter():
    while True:
        try:
            side=float(input("Enter the side length: "))
            break
        except:
            ValueError
            print("Enter a valid value")
    perimeter = side * 3
    print("The perimeter of the triangle =", perimeter)

def triangle_area():
    while True:
        try:
            base=float(input("Enter the base length: "))
            break
        except:
            ValueError
            print("Enter a valid value")
    while True:
        try:
            height=float(input("Enter the height of the triangle: "))
            break
        except:
            ValueError
    area = 0.5 * base * height
    print("The area of the triangle =", area)
#parallelogram
def parallelogram_perimeter():
    while True:
        try:
            length=float(input("Enter the length: "))
            break
        except:
            ValueError
            print("Enter a valid value")
    while True:
        try:
            width=float(input("Enter the width: "))
            break
        except:
            ValueError
            print("Enter a valid value")
    perimeter = 2 * (length + width)
    print("The perimeter of the parallelogram =", perimeter)

def parallelogram_area():
    while True:
        try:
            base=float(input("Enter the base: "))
            break
        except:
            ValueError
            print("Enter a valid value")
    while True:
        try:
            height=float(input("Enter the height: "))
            break
        except:
            ValueError
            print("Enter a valid value")
    area = base * height
    print("The area of the parallelogram =", area)
#Cube
def Cube_Volume():
    while True:
        try:
            sides=float(input("Enter the Side length: "))
            break
        except:
            ValueError
            print("Invalid number\nEnter a valid number")
    Volume=sides**3
    print(f"The of the Cube={Volume}")
def Cube_SA():
    while True:
        try:
            sides=float(input("Enter the side length: "))
            break
        except:
            ValueError
            print("Enter a valid number")
    Area_of_one_face=sides**2
    SA=Area_of_one_face*4
    print(f"The Surface Area of the Cube is {SA}")
def Cube_TA():
    while True:
        try:
            sides=float(input("Enter the side length: "))
            break
        except:
            ValueError
            print("Enter a valid number")
    Area_of_one_face=sides**2
    TA=Area_of_one_face*6
    print(f"The Surface Area of the Cube is {TA}")
# Cuboid
def Cuboid_volume():
    while True:
        try:
            length=float(input("Enter the length: "))
        except:
            ValueError
            print("Invalid number")
        try:
            width=float(input("Enter the width: "))
            break
        except:
            ValueError
            print("Enter a valid number")
        try:
            height=float(input("Enter the Height: "))
            break
        except:
            ValueError
            print("Enter a valid number")
    Volume=length*width*height
    print(f"the Volume of the Cuboid is {Volume}")
# def Cuboid_SA():
#     while True:
#         try:
#             length
while True:
    print("X" * 50)
    print("Hello\nWelcome to our program")
    shape_like=input("2D OR 3D\n").upper()
    if shape_like == "2D":
        print("Select the shape you want\n1. Square\n2. Rectangle\n3. Circle\n4. Triangle\n5. Parallelogram\n6. Exit")
        shape_name = input("").lower()
        if shape_name == "1" or shape_name == "square":
            while True:
                prem_or_area_square = input("Do you want to get the\n1. Perimeter\n2. Area\n").lower()
                if prem_or_area_square == "1" or prem_or_area_square == "perimeter":
                    square_perimeter()
                    break
                elif prem_or_area_square == "2" or prem_or_area_square == "area":
                    square_area()
                    break
                else:
                    print("Please enter a valid answer")
        
        elif shape_name == "2" or shape_name == "rectangle":
            while True:
                prem_or_area_rectangle = input("Do you want to get the\n1. Perimeter\n2. Area\n").lower()
                if prem_or_area_rectangle == "1" or prem_or_area_rectangle == "perimeter":
                    rectangle_perimeter()
                    break
                elif prem_or_area_rectangle == "2" or prem_or_area_rectangle == "area":
                    rectangle_area()
                    break
                else:
                    print("Please enter a valid answer")
        
        elif shape_name == "3" or shape_name == "circle":
            while True:
                prem_or_area_circle = input("Do you want to get the\n1. Perimeter\n2. Area\n").lower()
                if prem_or_area_circle == "1" or prem_or_area_circle == "perimeter":
                    circle_perimeter()
                    break
                elif prem_or_area_circle == "2" or prem_or_area_circle == "area":
                    circle_area()
                    break
                else:
                    print("Please enter a valid answer")
        
        elif shape_name == "4" or shape_name == "triangle":
            while True:
                prem_or_area_triangle = input("Do you want to get the\n1. Perimeter\n2. Area\n").lower()
                if prem_or_area_triangle == "1" or prem_or_area_triangle == "perimeter":
                    triangle_perimeter()
                    break
                elif prem_or_area_triangle == "2" or prem_or_area_triangle == "area":
                    triangle_area()
                    break
                else:
                    print("Please enter a valid answer")
        
        elif shape_name == "5" or shape_name == "parallelogram":
            while True:
                prem_or_area_parallelogram = input("Do you want to get the\n1. Perimeter\n2. Area\n").lower()
                if prem_or_area_parallelogram == "1" or prem_or_area_parallelogram == "perimeter":
                    parallelogram_perimeter()
                    break
                elif prem_or_area_parallelogram == "2" or prem_or_area_parallelogram == "area":
                    parallelogram_area()
                    break
                else:
                    print("Please enter a valid answer")
        
        elif shape_name == "6" or shape_name == "exit":
            print("Thank you for using our program\nBye Bye")
            break
    if shape_like=="3D":
        shape_name3d=input("Enter the shape you want\n1:Cube\n2:Cuboid\n3:Exit").lower()
        if shape_name3d == "1" or shape_name3d == "cube":
            vol_or_are=input("1:Volume\n2:Surface Area\n3:Total area").lower()
            if vol_or_are == "1" or vol_or_are == "volume":
                Cube_Volume()
            elif vol_or_are == "2" or vol_or_are == "surface area":
                Cube_SA()
            elif vol_or_are == "3" or vol_or_are == "total area":
                Cube_TA()
        elif shape_name3d == "3" or shape_name3d == "exit":
            print("Bye Bye")
            break
    
    else:
        print("Please enter a valid answer")