# Student : Matthew Kiddle
# UCID: 30329983
# Tutorial: 03

chartColours = ["red", "orange", "yellow", "green", "blue", "purple"]

chartType = input("Enter the type of chart you would like to create (bar or pie): ")
title = input("Enter the title: ")

#Call code if player inputs bar
if chartType == "bar":

    #Get User Input
    numOfBars = int(input("Enter the number of bars(2-6): "))
    gridInterval = int(input("Enter the interval for the grid lines(10-100): "))
    yAxisLabel = input("Enter the label for the y-axis: ")

    #Ask for input according to number of sections user wants
    for i in range(numOfBars):
        barLabel = input("Enter the label of bar " + str(i + 1) + ": ")
        barValue = int(input("Enter the value of bar " + barLabel + ": "))

    from SimpleGraphics import *
    #Draw the bar chart

#call code if player input pie
elif chartType == "pie":

    radius = 200;
    numOfSections = int(input("Enter the number of sections(2-6) "))
    totalValue = int(input("Enter the total value of the pie chart: "))
    sectionLabel = [""] * numOfSections
    sectionValue = [0] * numOfSections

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
        pieSlice(300, 200, radius, radius, 360 * (sum(sectionValue[:i]) / totalValue), 360 * (sectionValue[i] / totalValue))

#Draws and calculates last pieSlice
    setFill(chartColours[numOfSections - 1])
    pieSlice(300, 200, radius, radius, 360 * sum(sectionValue)/totalValue, 360 * (totalValue -sum(sectionValue)) / totalValue)

    #Draw the Title
    setFont("Arial", 20, "bold")
    text(400, 150, title)

    #Draw the legend
    for i in range(numOfSections):
        setFont("Arial", 12)
        setFill(chartColours[i])
        rect(600, 200 + (i * 30), 20, 20)
        setOutline("black")
        text(660, 210 + (i * 30), sectionLabel[i])