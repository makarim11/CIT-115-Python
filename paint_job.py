# Name: Makarim Ali
# Assignment: Paint Estimator
# Reflection: I learned how to use \n from a Python help video I watched and I learned how to use it and I liked how it starts a new line
# I struggled with making sense of the parameters within functions
# A function is a reusable piece of code that prforms a certain task. You can define it with def and use the function by calling its name with any needed parameters inside the parenthesis
# 1. It can help organize your code
# 2. It can save time by now having to retype the same lines of code over and over again

import math


def getFloatInput(sPromptText):
    while True:
        sRawInput = input(sPromptText)
        try:
            fNumber = float(sRawInput)
            if fNumber <= 0:
                print("Error: Value must be greater than zero.")
            else:
                return fNumber
        except ValueError:
            print("Error: Please enter a valid number.")


def getGallonsOfPaint(fWallSqFt, fFeetPerGallon):
    iGallons = int(math.ceil(fWallSqFt / fFeetPerGallon))
    return iGallons


def getLaborHours(fLaborHoursPerGallon, iTotalGallons):
    fHours = fLaborHoursPerGallon * iTotalGallons
    return float(fHours)


def getLaborCost(fTotalLaborHours, fLaborChargePerHour):
    fCost = fTotalLaborHours * fLaborChargePerHour
    return float(fCost)


def getPaintCost(iTotalGallons, fPaintPrice):
    fCost = iTotalGallons * fPaintPrice
    return float(fCost)


def getSalesTax(sState):
    sCleanState = sState.strip().upper()
    if sCleanState == "CT":
        return 0.06
    elif sCleanState == "MA":
        return 0.0625
    elif sCleanState == "ME":
        return 0.085
    elif sCleanState == "NH":
        return 0.0
    elif sCleanState == "RI":
        return 0.07
    elif sCleanState == "VT":
        return 0.06
    else:
        return 0.0


def showCostEstimate(
    sLastName,
    iGallons,
    fHours,
    fPaintCost,
    fLaborCost,
    fTaxAmount,
    fTotalCost,
):
    fPaintRounded = round(fPaintCost, 2)
    fLaborRounded = round(fLaborCost, 2)
    fTaxRounded = round(fTaxAmount, 2)
    fTotalRounded = round(fTotalCost, 2)

    sOutputLines = (
        "Gallons of paint: " + str(iGallons) + "\n"
        + "Hours of labor: " + str(round(fHours, 2)) + "\n"
        + "Paint charges: $" + str(fPaintRounded) + "\n"
        + "Labor charges: $" + str(fLaborRounded) + "\n"
        + "Tax: $" + str(fTaxRounded) + "\n"
        + "Total cost: $" + str(fTotalRounded) + "\n"
    )

    print(sOutputLines, end="")

    sFileName = sLastName.strip() + "_PaintJobOutput.txt"
    oOutFile = open(sFileName, "w")
    oOutFile.write(sOutputLines)
    oOutFile.close()

    print("File: " + sFileName + " was created.")


def main():
    fWallSpace = getFloatInput("Enter wall space in square feet: ")
    fPaintPrice = getFloatInput("Enter paint price per gallon: ")
    fFeetPerGallon = getFloatInput("Enter feet per gallon: ")
    fLaborHoursPerGallon = getFloatInput("How many labor hours per gallon: ")
    fLaborRate = getFloatInput("Labor charge per hour: ")

    sState = input("State job is in: ")
    sLastName = input("Customer Last Name: ")

    iTotalGallons = getGallonsOfPaint(fWallSpace, fFeetPerGallon)
    fTotalLaborHours = getLaborHours(fLaborHoursPerGallon, iTotalGallons)
    fLaborCost = getLaborCost(fTotalLaborHours, fLaborRate)
    fPaintCost = getPaintCost(iTotalGallons, fPaintPrice)

    fTaxRate = getSalesTax(sState)
    fSubtotal = fPaintCost + fLaborCost
    fTaxAmount = fSubtotal * fTaxRate
    fTotalCost = fSubtotal + fTaxAmount

    showCostEstimate(
        sLastName,
        iTotalGallons,
        fTotalLaborHours,
        fPaintCost,
        fLaborCost,
        fTaxAmount,
        fTotalCost,
    )


main()
