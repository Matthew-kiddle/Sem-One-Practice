# Student : Matthew Kiddle
# UCID: 30329983
# Tutorial: 03

from SimpleGraphics import *

chartType = input("Enter the type of chart you would like to create (bar or pie): ")
title = input("Enter the title: ")

if chartType == "bar":

    numOfBars = int(input("Enter the number of bars(2-6): "))

elif chartType == "pie":
    numOfSections = int(input("Enter the number of sections(2-6) "))
    totalValue = int(input("Enter the total value of the pie chart: "))

    for i in numOfSections:
        sectionValue[i] = int(input("Enter the value of section " + str(i + 1) + ": "))
        