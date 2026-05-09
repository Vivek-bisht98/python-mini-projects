"""Write a Python program to calculate the final take-home salary after a mandatory 18% deduction (e.g., PF/Insurance)
 and progressive tax brackets. The user should input their gross salary
->Less than ₹5,00,000: No additional tax.
->₹5,00,000 - ₹9,99,999: Deduct an additional 10% tax.
->₹10,00,000 - ₹19,99,999: Deduct an additional 20% tax.
->₹20,00,000 and above: Deduct an additional 30% tax."""


salary=int(input("Enter your salary: "))
new_salary=salary-0.18*salary
if salary<500000:
    print(new_salary)
elif salary<1000000:
    print(new_salary-0.1*new_salary)
elif salary<2000000:
    print(new_salary-0.2*new_salary)
else:
    print(new_salary-0.3*new_salary)