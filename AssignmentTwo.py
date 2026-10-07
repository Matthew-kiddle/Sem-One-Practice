# Student : Matthew Kiddle
# UCID: 30329983
# Tutorial: 03

from SimpleGraphics import *

chartType = input("Enter the type of chart you would like to create (bar or pie): ")
title = input("Enter the title: ")

#Call code if player inputs bar
if chartType == "bar":

    numOfBars = int(input("Enter the number of bars(2-6): "))
    gridInterval = int(input("Enter the interval for the grid lines(10-100): "))
    yAxisLabel = input("Enter the label for the y-axis: ")

    #Ask for input according to number of sections user wants
    for i in range(numOfBars):
        barLabel = input("Enter the label of bar " + str(i + 1) + ": ")
        barValue = int(input("Enter the value of bar " + barLabel + ": "))

#call code if player input pie
elif chartType == "pie":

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