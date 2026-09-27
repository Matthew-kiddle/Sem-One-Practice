# Student : Matthew Kiddle
# UCID: 30329983
# Tutorial: 03

#Gather User Input
title = input("Enter the title: ")

barValueOne = float(input("Enter value of first Bar: "))
barValueTwo = float(input("Enter value of second Bar: "))
barValueThree = float(input("Enter value of third Bar: "))

barColourOne = input("Enter colour of first Bar: ")
barColourTwo = input("Enter colour of second Bar: ")
barColourThree = input("Enter colour of third Bar: ")

barX = float(input("Enter the x position of the bars: "))
barY = float(input("Enter the y position of the bars: "))

#Width of bars on graph
barWidth = 85
#Distance between bars on graph
barDistance = 15

from SimpleGraphics import *

#Print the title
setFont("Arial", 20, "bold")
text(barX + barWidth * 1.5 + barDistance + 50, barY - 315, title)

#draw outline of graph
line(barX, barY - 300, barX, barY, barX + 400, barY)

#Draw the first bar
setFill(barColourOne)
rect(barX + 50, barY - barValueOne, barWidth, barValueOne)

#draw the second bar
setFill(barColourTwo)
rect(barX + 50 + barDistance + barWidth, barY - barValueTwo, barWidth, barValueTwo)

#draw the third bar
setFill(barColourThree)
rect(barX + 50 + 2 * barDistance + 2 * barWidth, barY - barValueThree, barWidth, barValueThree)
