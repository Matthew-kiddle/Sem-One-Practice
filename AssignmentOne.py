# Student : Matthew Kiddle
# UCID: 30329983

#Gather User Input
#title = input("Enter the title: ")

barValueOne = float(input("Enter value of first Bar: "))
barValueTwo = float(input("Enter value of second Bar: "))
barValueThree = float(input("Enter value of third Bar: "))

barColourOne = input("Enter colour of first Bar: ")
barColourTwo = input("Enter colour of second Bar: ")
barColourThree = input("Enter colour of third Bar: ")

barX = float(input("Enter the x position of the bars: "))
barY = float(input("Enter the y position of the bars: "))

from SimpleGraphics import *

setFont("Arial", 20, "bold")

#Draw the first bar
setFill(barColourOne)
rect(barX + 50, barY - barValueOne, 100, barValueOne)
#text()

#draw the second bar
setFill(barColourTwo)
rect(barX + 165, barY - barValueTwo, 100, barValueTwo)
#text()

#draw the third bar
setFill(barColourThree)
rect(barX + 280, barY - barValueThree, 100, barValueThree)
#text()
