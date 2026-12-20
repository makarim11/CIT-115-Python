# Name: Makarim Ali
# Code Name: Planetary Weihts
#   - I liked using constants and math formulas in to calculate real world facts
#   - I struggled with getting the column aligment to match the same poutput a little 
#   - I used the format function with my as width 10 and decimal as 2 so the numbers look neat
#      1. How to declare and use named constants
#      2. How to format correctly
#      3. How to perform  calculations using formulas

GRAVITY_MERCURY = 0.38
GRAVITY_VENUS = 0.91
GRAVITY_MOON = 0.165
GRAVITY_MARS = 0.38
GRAVITY_JUPITER = 2.34
GRAVITY_SATURN = 0.93
GRAVITY_URANUS = 0.92
GRAVITY_NEPTUNE = 1.12
GRAVITY_PLUTO = 0.066

sNameMA = input("What is your name: ")

fWeightMA = float(input("What is your weight: "))

fMercuryMA = fWeightMA * GRAVITY_MERCURY
fVenusMA = fWeightMA * GRAVITY_VENUS
fMoonMA = fWeightMA * GRAVITY_MOON
fMarsMA = fWeightMA * GRAVITY_MARS
fJupiterMA = fWeightMA * GRAVITY_JUPITER
fSaturnMA = fWeightMA * GRAVITY_SATURN
fUranusMA = fWeightMA * GRAVITY_URANUS
fNeptuneMA = fWeightMA * GRAVITY_NEPTUNE
fPlutoMA = fWeightMA * GRAVITY_PLUTO

print(sNameMA, "here are your weights on our Solar System's planets:")
print("Weight on Mercury:", format(fMercuryMA, "10.2f"))
print("Weight on Venus:  ", format(fVenusMA, "10.2f"))
print("Weight on Moon:   ", format(fMoonMA, "10.2f"))
print("Weight on Mars:   ", format(fMarsMA, "10.2f"))
print("Weight on Jupiter:", format(fJupiterMA, "10.2f"))
print("Weight on Saturn: ", format(fSaturnMA, "10.2f"))
print("Weight on Uranus: ", format(fUranusMA, "10.2f"))
print("Weight on Neptune:", format(fNeptuneMA, "10.2f"))
print("Weight on Pluto:  ", format(fPlutoMA, "10.2f"))
