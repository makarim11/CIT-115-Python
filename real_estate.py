# Makarim Ali
# Real Estate Analyzer
# Reflection: What I liked about this assignment was building a list and calculating the min, max, median, and commission
#             I struggle with making sure the input validation loop handles every mistaken user input
#             A list is a built in data structure in python that can be used to store multiple peices of data in a single variable
#             In the paint estimator project you could use a list to store mutiple paint prices before calculating the total


def getFloatInput(sPromptMA):
    while True:
        sRawMA = input(sPromptMA)
        sCleanedMA = sRawMA.strip()
        try:
            fValueMA = float(sCleanedMA)
            if fValueMA > 0:
                return fValueMA
            else:
                print("Input a number that is greater than 0.")
        except ValueError:
            print("Input a number that is greater than 0.")


def getMedian(lstValuesMA):
    lstSortedMA = sorted(lstValuesMA)
    iCountMA = len(lstSortedMA)
    iMidMA = iCountMA // 2

    if iCountMA % 2 == 1:
        fMedianMA = float(lstSortedMA[iMidMA])
    else:
        fLeftMA = lstSortedMA[iMidMA - 1]
        fRightMA = lstSortedMA[iMidMA]
        fMedianMA = (fLeftMA + fRightMA) / 2.0

    return float(fMedianMA)


def formatCurrency(fAmountMA):
    fRoundedMA = round(float(fAmountMA), 2)
    sFormattedMA = format(fRoundedMA, ",.2f")
    return sFormattedMA


def main():
    lstSalesMA = []
    sContinueMA = "Y"

    while sContinueMA == "Y" or sContinueMA == "y":
        fSalesPriceMA = getFloatInput("Enter property sales value: ")
        lstSalesMA.append(fSalesPriceMA)

        sContinueMA = ""
        while sContinueMA != "Y" and sContinueMA != "y" and sContinueMA != "N" and sContinueMA != "n":
            sRawChoiceMA = input("Enter another value Y or N: ")
            sContinueMA = sRawChoiceMA.strip()

    lstSortedSalesMA = sorted(lstSalesMA)

    iIndexMA = 1
    for fSaleMA in lstSortedSalesMA:
        print("Property " + str(iIndexMA) + " $ " + formatCurrency(fSaleMA).rjust(12))
        iIndexMA = iIndexMA + 1

    fMinMA = min(lstSortedSalesMA)
    fMaxMA = max(lstSortedSalesMA)
    fTotalMA = sum(lstSortedSalesMA)
    fAverageMA = fTotalMA / len(lstSortedSalesMA)
    fMedianMA = getMedian(lstSortedSalesMA)
    fCommissionMA = fTotalMA * 0.03

    print("Property " + str(iIndexMA) + " $ " + formatCurrency(fSaleMA))
    print("Minimum:    $ " + formatCurrency(fMinMA))
    print("Maximum:    $ " + formatCurrency(fMaxMA))
    print("Total:      $ " + formatCurrency(fTotalMA))
    print("Average:    $ " + formatCurrency(fAverageMA))
    print("Median:     $ " + formatCurrency(fMedianMA))
    print("Commission: $ " + formatCurrency(fCommissionMA))


main()
