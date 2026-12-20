# Name: Makarim
# Assignment: Compound Loops
# Reflection:
#            # Reflection:
#             I liked seeing how the money grew every month and how the goal part figured out how many months it would take
#             I struggled with getting the while loop and try except to work right without getting stuck or crashing when someone types letters or negative numbers
#             Both while and for loops repeat code over and over again, but a for loop is usually used when you know how many times you want to repeat it and a while loop keeps going while a condition is true
#             There are 6 loops in the code
#             Share 3 things you learned on this assignment:
#             1. How to use try and except with loops
#             2. How to distinguish whether to use a for loop or while loop
#             3. How to calculate monthly compund interest 

fDepositMA = 0.0
bValidMA = False
while bValidMA == False:
    try:
        fDepositMA = float(input("What is the Original Deposit (positive value): "))
        if fDepositMA <= 0:
            print("Input must a positive numeric value")
        else:
            bValidMA = True
    except ValueError:
        print("Input must a positive numeric value")

fRateMA = 0.0
bValidMA = False
while bValidMA == False:
    try:
        fRateMA = float(input("What is the Interest Rate (positive value): "))
        if fRateMA <= 0:
            print("Input must a positive numeric value")
        else:
            bValidMA = True
    except ValueError:
        print("Input must a positive numeric value")

iMonthsMA = 0
bValidMA = False
while bValidMA == False:
    try:
        iMonthsMA = int(input("What is the Number of Months (positive value): "))
        if iMonthsMA <= 0:
            print("Input must a positive numeric value")
        else:
            bValidMA = True
    except ValueError:
        print("Input must a positive numeric value")

fGoalMA = 0.0
bValidMA = False
while bValidMA == False:
    try:
        fGoalMA = float(input("What is the Goal Amount (can enter 0 but not negative)): "))
        if fGoalMA < 0:
            print("Input must 0 or greater")
        else:
            bValidMA = True
    except ValueError:
        print("Input must 0 or greater")

fMonthlyRateMA = (fRateMA / 100.0) / 12.0
fBalanceMA = fDepositMA

for iMonthNumMA in range(1, iMonthsMA + 1):
    fInterestMA = fBalanceMA * fMonthlyRateMA
    fBalanceMA = fBalanceMA + fInterestMA
    print("Month:", format(iMonthNumMA), "Account Balance is: $", format(fBalanceMA))

if fGoalMA > 0:
    fGoalBalanceMA = fDepositMA
    iGoalMonthsMA = 0
    while fGoalBalanceMA < fGoalMA:
        fGoalBalanceMA = fGoalBalanceMA + (fGoalBalanceMA * fMonthlyRateMA)
        iGoalMonthsMA = iGoalMonthsMA + 1
    print("It will take:", format(iGoalMonthsMA), "months to reach the goal of $", format(fGoalMA))
