# Student : Matthew Kiddle
# UCID: 30329983
# Tutorial: 03

#Gather User Input
title = input("Enter the title: ")

barValueOne = float(input("Enter value of first bar: "))
barValueTwo = float(input("Enter value of second bar: "))
barValueThree = float(input("Enter value of third bar: "))

barColourOne = input("Enter colour of first bar: ")
barColourTwo = input("Enter colour of second bar: ")
barColourThree = input("Enter colour of third bar: ")

graphX = float(input("Enter the x position of the graph: "))
graphY = float(input("Enter the y position of the graph: "))

#Width of bars on graph
barWidth = 85
#Distance between bars on graph
barDistance = 15

from SimpleGraphics import *

#Print the title
setFont("Arial", 20, "bold")
text(graphX + barWidth * 1.5 + barDistance + 50, graphY - 315, title)

#draw outline of graph
line(graphX, graphY - 300, graphX, graphY, graphX + 400, graphY)

#Draw the first bar
setFill(barColourOne)
rect(graphX + 57, graphY - barValueOne, barWidth, barValueOne)

#draw the second bar
setFill(barColourTwo)
rect(graphX + 57 + barDistance + barWidth, graphY - barValueTwo, barWidth, barValueTwo)

#draw the third bar
setFill(barColourThree)
rect(graphX + 57 + 2 * barDistance + 2 * barWidth, graphY - barValueThree, barWidth, barValueThree)
