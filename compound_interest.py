# Name: Makarim Ali
# Code Name: Compound Interest
#   - I liked seeing how mathematical formulas can be used in python to solve real word problems
#   - I struggled at first with trying to use the formula and understanding how it worked
#   - You need to use parenthesis so you can use the proper order of opertions PEMDAS
#     1. How to convert user input to other variables
#     2. How to format numeric outputs for example how i did with the currenct
#     3. How to work with math formulas using Python arithmatic

fPVMA = float(input("Enter the starting principal: "))
fRMA = float(input("Enter the annual interest rate: "))
iMMA = int(input("How many times per year is the interest compounded? "))
fTMA = float(input("For how many years will the account earn interest? "))

fRateMA = fRMA / 100

fFVMA = fPVMA * (1 + fRateMA / iMMA) ** (iMMA * fTMA)

sYearsMA = f"{fTMA:g}"

print("At the end of", sYearsMA, "years you will have $", format(fFVMA, ",.2f"))
