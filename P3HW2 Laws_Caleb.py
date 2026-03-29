#Caleb Laws
#3/29/2026
#P3HW2 - Salary Calculator
#This program calculates the gross pay for an employee based on their hourly wage, pay rate, and hours worked with calculated overtime.

#Get user's name or name of employee
name = input("Please enter your name: ")

#Get the hours the employee worked
hours_worked = float(input("Enter the hours you worked: "))

#Get the hourly wage of the employee
hourly_wage = float(input("Enter your hourly wage: "))

#Calculate the regular hour pay and gross pay with overtime
if hours_worked > 40:
        overtime_hours = hours_worked - 40
        regular_hours = 40
        
        # Calculate pay
        reg_pay = regular_hours * hourly_wage
        ot_pay = overtime_hours * (hourly_wage * 1.5)
        gross_pay = reg_pay + ot_pay
else:
        overtime_hours = 0
        ot_pay = 0
        reg_pay = hours_worked * hourly_wage
        gross_pay = reg_pay

#Display the Name of the employee, hours worked, and hourly wage
print(f"Employee Name: {name}")
print(f"Hours Worked: {hours_worked}")
print(f"Hourly Wage: ${hourly_wage:.2f}")

#Display information and the gross pay
print (f"employee name {name}")

print (f"hours worked {hours_worked} pay rate {hourly_wage} overtime {overtime_hours}  overtime pay {overtime_hours * hourly_wage * 1.5:.2f} regular hour pay {40 * hourly_wage:.2f} gross pay {gross_pay:.2f}")
