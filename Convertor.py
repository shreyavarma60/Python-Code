def rupee_to_dollar (rupee):
    rs = rupee/91
    return  rs

def celcius_to_farenheit(celcius):
    far = celcius*(9/5)+32
    return far


def inch_to_feet(length):
     inch =  length/12
     return inch

print ("\nChoose a converter")
print("1.Rupee to Dollar")
print("2.Celcius to Farenheit")
print("3.Inch to Feet")

choice= input("Enter your choice= ")
if choice == "1":
    r=float(input("Enter Rupee Value= "))
    print("Rupee to Dollar is= ",rupee_to_dollar(r))

elif choice == "2":
    c=float(input("Enter Celcius Value= "))
    print("Celcius to farenheit is= ",celcius_to_farenheit(c))

elif choice == "3":
    l=float(input("Enter length= "))
    print("Inch to feet is= ",inch_to_feet(l))  

else:
    print("Invalid Choice")   
