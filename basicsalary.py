# Program to calculate Gross Salary of an Employee

# Taking Basic Salary input from user
bs = float(input("Enter Basic Salary: "))

# Calculating allowances
da = 0.70 * bs   # 70% of Basic Salary
ta = 0.30 * bs   # 30% of Basic Salary
hra = 0.10 * bs  # 10% of Basic Salary

# Calculating Gross Salary
gross_salary = bs + da + ta + hra

# Displaying results
print("\n--- Salary Details ---")
print("Basic Salary:", bs)
print("Dearness Allowance (70%):", da)
print("Travel Allowance (30%):", ta)
print("House Rent Allowance (10%):", hra)
print("Gross Salary:", gross_salary)