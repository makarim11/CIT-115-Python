# Name: Makarim
# Assignment: Temp Converter
# Reflection: I liked how I played with different types of if statements
#             I struggled with asking for user input because I forgot how to do it so I had to go back to my previous coding assingments to learn it again
#             They are alike because all 3 of them test conditions and then runs the code if the condition is true. But they are different in how many outcomes they handle for example an if statement: if the statement is true, then it runs. if the code it not true it just moves on with the code. An if-else statement checks if the condition is true and if it does it runs the code inside the if statement but if its false it runs the code in the else. For an if else if else it runs the code inside the if if its true, if not, then it will check if the condition for the else if is true and if not it will just run the else
#             I learned how to convert C into F and vice versa, I learned how to take user input, and I learned how to properly and efficiently use the if/elif/else commands

print("Makarim's Temperature Converter:")
fTempEnteredMA = float(input("Enter a temperature: "))
sUnitChoiceMA = input("Is the temp F for Fahrenheit or C for Celsius? ")

if sUnitChoiceMA == "F" or sUnitChoiceMA == "f":
    if fTempEnteredMA > 212:
        print("Temp can not be > 212")
    else:
        fCelsiusMA = (5.0 / 9) * (fTempEnteredMA - 32)
        print("The Celsius equivalent is:", format(fCelsiusMA, ".1f"))

elif sUnitChoiceMA == "C" or sUnitChoiceMA == "c":
    if fTempEnteredMA > 100:
        print("Temp can not be > 100")
    else:
        fFahrenheitMA = ((9.0 / 5.0) * fTempEnteredMA) + 32
        print("The Fahrenheit equivalent is:", format(fFahrenheitMA, ".1f"))

else:
    print("Enter a F or C")
