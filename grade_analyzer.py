# Name: Makarim
# Assignment: Grade Analyzer
# Reflection: 
#             I liked how there was an option to choose to waive the lowest grade
#             I struggled with writing the code logic for dropping the lowest grade
#             I figured it out by individually comparing all 4 test results with and statments and then I added everything togeher excpet the lowest and averaged it
#             I learned how to use and commands in a scenerio like this, how to average in python, and how to use relational operators properly

sNameMA = input("Name of person that we are calculating the grades for: ")
iTest1MA = int(input("Test 1: "))
iTest2MA = int(input("Test 2: "))
iTest3MA = int(input("Test 3: "))
iTest4MA = int(input("Test 4: "))
sDropLowestMA = input("Do you wish to Drop the Lowest Grade Y or N? ")

if iTest1MA < 0 or iTest2MA < 0 or iTest3MA < 0 or iTest4MA < 0:
    print("Test scores must be greater than 0")
    exit()

if sDropLowestMA != "Y" and sDropLowestMA != "N":
    sDropLowestMA = input("Enter Y or N to Drop the Lowest Grade.")

if sDropLowestMA == "Y":
    if iTest1MA <= iTest2MA and iTest1MA <= iTest3MA and iTest1MA <= iTest4MA:
        fTotalMA = iTest2MA + iTest3MA + iTest4MA
        
    elif iTest2MA <= iTest1MA and iTest2MA <= iTest3MA and iTest2MA <= iTest4MA:
        fTotalMA = iTest1MA + iTest3MA + iTest4MA
        
    elif iTest3MA <= iTest1MA and iTest3MA <= iTest2MA and iTest3MA <= iTest4MA:
        fTotalMA = iTest1MA + iTest2MA + iTest4MA
        
    else:
        fTotalMA = iTest1MA + iTest2MA + iTest3MA

    fAverageMA = fTotalMA / 3.0
else:
    fTotalMA = iTest1MA + iTest2MA + iTest3MA + iTest4MA
    fAverageMA = fTotalMA / 4.0

fRoundedAvgMA = round(fAverageMA, 1)

if fRoundedAvgMA >= 97.0:
    sLetterGradeMA = "A+"
    
elif fRoundedAvgMA >= 94.0:
    sLetterGradeMA = "A"
    
elif fRoundedAvgMA >= 90.0:
    sLetterGradeMA = "A-"
    
elif fRoundedAvgMA >= 87.0:
    sLetterGradeMA = "B+"
    
elif fRoundedAvgMA >= 84.0:
    sLetterGradeMA = "B"
    
elif fRoundedAvgMA >= 80.0:
    sLetterGradeMA = "B-"
    
elif fRoundedAvgMA >= 77.0:
    sLetterGradeMA = "C+"
    
elif fRoundedAvgMA >= 74.0:
    sLetterGradeMA = "C"
    
elif fRoundedAvgMA >= 70.0:
    sLetterGradeMA = "C-"
    
elif fRoundedAvgMA >= 67.0:
    sLetterGradeMA = "D+"
    
elif fRoundedAvgMA >= 64.0:
    sLetterGradeMA = "D"
    
elif fRoundedAvgMA >= 60.0:
    sLetterGradeMA = "D-"
    
else:
    sLetterGradeMA = "F"

print(sNameMA, "test average is:", format(fAverageMA, ".1f"))
print("Letter Grade for the test is:", sLetterGradeMA)
