print("Welcome to area calculator")
def area_circle(radius):
 return 3.142 * radius *radius
def area_rectangle(length,breadth):
 return length * breadth
def area_triangle(base,height):
 return 0.5 * base * height
print("\n choose a geometric figure:")
print("1.Circle")
print ("2.Rectangle")
print("3.Triangle")
choice = input ("Enter your choice: ")
if choice == "1":
   r=float(input("Enter radius of circle: "))
   print("Area of circle= ",area_circle(r))

elif choice == "2":
  l= float(input("Enter length of the rectangle: "))
  b=float(input("Enter breadth of the rectangle: "))
  print("Area of rectangle= ",area_rectangle(l,b))

elif choice == "3":
  b=float(input("Enter base of triangle: "))
  h=float(input("Enter height of triangle: "))
  print("Area of triangle= ",area_triangle(b,h))

else:
  print("Choice Invalid")
