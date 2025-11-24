#programs to compute areas of a square rectangle and circle (rounded to 2 decimal places)

# Square
side = float(input("what is the length of a side of the square? "))
square_area = side ** 2
print(f"The area of the square is: {square_area: .2f}")

# Rectangle 
Length = float(input("What is the length of rectangle? "))
Width = float(input("what is the width of the rectangle? "))
rectangle_area = Length * Width
print(f"The area of rectangle is: {rectangle_area: .2f} ")

# Circle
radius = float(input("What is the radius of the circle? "))
circle_area = 3.14 * (radius ** 2)
print(f"The area of the circle is: {circle_area: .2f} ")


