# Student : Matthew Kiddle
# UCID: 30329983
# Tutorial: 03
from SimpleGraphics import*

chartColours = ["red", "orange", "yellow", "green", "blue", "purple"]

chartType = input("Enter the type of chart you would like to create (bar or pie): ")
title = input("Enter the title: ")

#Call code if player inputs bar
if chartType == "bar":

    #Get User Input
    numOfBars = int(input("Enter the number of bars(2-6): "))
    gridInterval = int(input("Enter the interval for the grid lines(10-100): "))
    yAxisLabel = input("Enter the label for the y-axis: ")

    barLabel = [""] * numOfBars
    barValue = [0] * numOfBars
    #Ask for input according to number of sections user wants
    for i in range(numOfBars):
        barLabel[i] = input("Enter the label of bar " + str(i + 1) + ": ")
        barValue[i] = int(input("Enter the value of bar " + barLabel[i] + ": "))

    from SimpleGraphics import *
    #Draw the bar chart
    setFill("white")
    setOutline("black")
    rect(100, 100, 600, 400)

    #Draw interval lines and labels
    for i in range(400 // gridInterval + 1):
        setFill("black")
        setOutline("black")
        line(100, 500 - i * gridInterval, 700, 500 - i * gridInterval)
        text(725, 500 - i * gridInterval, str(i * gridInterval))

    #Title and y-axis label
    setFont("Arial", 20, "bold")
    text(400, 75, title)
    setFont("Arial", 16)
    text(50, 300, yAxisLabel)

    barWidth = 75
    distanceBetweenBars = (600 - (numOfBars * barWidth)) / (numOfBars + 1)
    #Draw the bars
    for i in range(numOfBars):
        setFill(chartColours[i])
        rect(100 + (i + 1) * distanceBetweenBars + i * barWidth, 500 - barValue[i], barWidth, barValue[i])
        setOutline("black")
        text(137 + (i + 1) * distanceBetweenBars + i * barWidth, 515 - barValue[i], barValue[i])
        text(137 + (i + 1) * distanceBetweenBars + i * barWidth, 515, barLabel[i])

#call code if player input pie
elif chartType == "pie":

    #Initialize variables and get user input
    numOfSections = int(input("Enter the number of sections(2-6) "))
    totalValue = int(input("Enter the total value of the pie chart: "))
    sectionLabel = [""] * numOfSections
    sectionValue = [0] * numOfSections
    diameter = 400

    #Ask for input according to number of sections user wants
    for i in range(numOfSections - 1):
        sectionLabel[i] = input("Enter the label of section " + str(i + 1) + ": ")
        sectionValue[i] = int(input("Enter the value of section " + sectionLabel[i] + ": "))
    #Only asks for label of last section and calculates the value
    sectionLabel[numOfSections - 1] = input("Enter the label of section " + str(numOfSections) + ": ")

    from SimpleGraphics import *
    #Draw the pie chart by running loop for each section
    for i in range(numOfSections - 1):
        setFill(chartColours[i])
        pieSlice(200, 100, 200, diameter, 360 * (sum(sectionValue[:i]) / totalValue), 360 * (sectionValue[i] / totalValue))

#Draws and calculates last pieSlice
    setFill(chartColours[numOfSections - 1])
    pieSlice(200, 100, 200, diameter, 360 * sum(sectionValue)/totalValue, 360 * (totalValue -sum(sectionValue)) / totalValue)

    #Draw the Title
    setFont("Arial", 20, "bold")
    text(400, 75, title)

    #Draw the legend
    for i in range(numOfSections):
        setFont("Arial", 12)
        setFill(chartColours[i])
        rect(700, 200 + (i * 75), 30, 30)
        setOutline("black")
        text(715, 185 + (i * 75), sectionLabel[i])