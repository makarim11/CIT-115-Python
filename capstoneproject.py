# Makarim Ali
# Capstone Project
# Reflection: What I liked about this assignment was it included everything we learned
#             this semester so I could get a recap of everything we did and put it into 
#             practice
#             I struggled with recalling the things we learned in the past so I
#             had to go back and relearn some of it again.

#              In this course I learned how to deal with variables, conversions, if/elif/else,
#              try/except,loops, functions, lists, string methods, and file outputs and all
#              the ways to deal with them. The temperature converter and grade analizer
#              assignments helped me deal with if/elif/else statements to help me
#              understand them deeper and how they work by making decisions in you code.
#              The interest loops helped me understand while and for loops very well and
#              aslo the I got to use try and except incase if the user made  a typing mistake
#              and I prompted them to retype it again. The paint job assingment helped me
#              understand functions because I broke down alot of mathematical work into
#              using functions to do it for me so I could save time and make it organized.
#              I also learned about file processing in this assignment and writing data
#              to external files and the modes such as the "w" "r" and "a" commands for files.
#              In the string methods assigment I learned the different ways you could alter a
#              string and that a string isnt changable but you can alter it with a method and
#              you have to store it in a new variable. I also lerned about variables and lists
#              so if you want your variable to store multiple things you would use a list.
              


def format_money(fAmountMA):
    fRoundedMA = round(float(fAmountMA), 2)
    sFormattedMA = format(fRoundedMA, ",.2f")
    return sFormattedMA


def PromptForInput(sPromptMA):
    fValueMA = 0.0
    bValidMA = False

    while bValidMA == False:
        sInputMA = input(sPromptMA)
        sInputMA = sInputMA.strip()
        try:
            fValueMA = float(sInputMA)
            if fValueMA > 0:
                bValidMA = True
            else:
                print("Enter a number that is > 0")
        except:
            print("Enter a number that is > 0")

    return fValueMA


def Deposit(fBalanceMA, lstHistoryMA):
    fAmountMA = PromptForInput("Enter deposit amount: ")
    fBalanceMA = fBalanceMA + fAmountMA

    sLabelMA = "Deposited:"
    sMoneyMA = format_money(fAmountMA)
    sRecordMA = sLabelMA + "|" + sMoneyMA
    lstHistoryMA.append(sRecordMA)

    print("Deposit successful! New balance: $ " + format_money(fBalanceMA))
    return fBalanceMA


def Withdraw(fBalanceMA, lstHistoryMA):
    fAmountMA = PromptForInput("Enter withdrawal amount: ")

    if fAmountMA > fBalanceMA:
        print("Insufficient funds.")
        return fBalanceMA

    fBalanceMA = fBalanceMA - fAmountMA

    sLabelMA = "Withdrew:"
    sMoneyMA = format_money(fAmountMA)
    sRecordMA = sLabelMA + "|" + sMoneyMA
    lstHistoryMA.append(sRecordMA)

    print("Withdrawal successful! New balance: $ " + format_money(fBalanceMA))
    return fBalanceMA


def CheckBalance(fBalanceMA):
    print("Your current balance is: $ " + format_money(fBalanceMA))

def build_history_lines(lstHistoryMA):
    lstLinesMA = []
    sBorderMA = "+" + ("-" * 46) + "+"
    lstLinesMA.append(sBorderMA)

    for sItemMA in lstHistoryMA:
        lstPartsMA = sItemMA.split("|")
        sTypeMA = lstPartsMA[0]
        sAmountMA = lstPartsMA[1]
        sRowMA = "| " + sTypeMA.ljust(20) + "$ " + sAmountMA.rjust(21) + " |"
        lstLinesMA.append(sRowMA)

    lstLinesMA.append(sBorderMA)
    return lstLinesMA


def TransactionHistory(lstHistoryMA):
    print("Transaction History:")
    lstLinesMA = build_history_lines(lstHistoryMA)
    for sLineMA in lstLinesMA:
        print(sLineMA)


def InterestApplication(fBalanceMA, lstHistoryMA):
    if fBalanceMA == 0:
        print("Balance is 0 and no interest will be calculated.")
        return fBalanceMA

    fRateMA = PromptForInput("Enter interest rate: ")
    fInterestMA = fBalanceMA * (fRateMA / 100 / 12)
    fInterestMA = round(fInterestMA, 2)
    fBalanceMA = fBalanceMA + fInterestMA

    sLabelMA = "Interest:"
    sMoneyMA = format_money(fInterestMA)
    sRecordMA = sLabelMA + "|" + sMoneyMA
    lstHistoryMA.append(sRecordMA)

    print(
        "Interest applied: "
        + format_money(fInterestMA)
        + "! New balance: $ "
        + format_money(fBalanceMA)
    )
    return fBalanceMA


def ProduceStatement(fBalanceMA, lstHistoryMA):
    sFileNameMA = "MABankStatements.txt"
    oFileMA = open(sFileNameMA, "w")

    oFileMA.write("MA's Python Mini Banking System\n")
    oFileMA.write("Transaction History:\n")

    lstLinesMA = build_history_lines(lstHistoryMA)
    for sLineMA in lstLinesMA:
        oFileMA.write(sLineMA + "\n")

    iCountMA = len(lstHistoryMA)
    oFileMA.write("Number of transactions: " + str(iCountMA) + "\n")
    oFileMA.write("Ending Balance: " + format_money(fBalanceMA) + "\n")
    oFileMA.close()


def main():
    sNameMA = "Makarim"
    print("Welcome to " + sNameMA + "'s Python Mini Banking System")

    fBalanceMA = 0.0
    lstHistoryMA = []
    sOptionMA = ""

    while sOptionMA != "6":
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. View Transaction History")
        print("5. Calculate and Apply Interest")
        print("6. Exit")

        sOptionMA = input("Choose an option (1-6): ")
        sOptionMA = sOptionMA.strip()

        if sOptionMA == "1":
            fBalanceMA = Deposit(fBalanceMA, lstHistoryMA)
        elif sOptionMA == "2":
            fBalanceMA = Withdraw(fBalanceMA, lstHistoryMA)
        elif sOptionMA == "3":
            CheckBalance(fBalanceMA)
        elif sOptionMA == "4":
            TransactionHistory(lstHistoryMA)
        elif sOptionMA == "5":
            fBalanceMA = InterestApplication(fBalanceMA, lstHistoryMA)
        elif sOptionMA == "6":
            ProduceStatement(fBalanceMA, lstHistoryMA)
            print("Thank you for using the banking system. Goodbye!")
        else:
            print("Invalid option. Please choose 1-6.")


main()
