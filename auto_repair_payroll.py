#Named constants to represent the base hours and
# the overtime multiplier
BASE_HOURS = 40 #Base hours per week
OT_MULTIPLIER = 1.5 #Overtime Multiplier

#Get hours worked and hourly pay rate
hours = float(input('Enter the number of hours worked: '))
pay_rate = float(input('Enter the hourly pay rate: '))

#Calculate and display the gross pay.
if hours > BASE_HOURS:
    overtime_hours = hours - BASE_HOURS
    overtime_pay = overtime_hours * pay_rate * OT_MULTIPLIER
    gross_pay = BASE_HOURS * pay_rate + overtime_pay
else:
    #Calculate gross pay without overtime.
    gross_pay = hours * pay_rate

#Display the gross pay.
print(f'The gross pay is ${gross_pay:,.2f}.')
