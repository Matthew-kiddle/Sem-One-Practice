#from turtle import Screen
#import turtle
#screen = turtle.Screen()
#print(screen.window_width())
#print(screen.window_height())

#1.9 fits laptop screen well
scaled = float(input("Screen Scale Factor")) #Scale Factor to fit screen size

from SimpleGraphics import * # *mean import everything


w = float(getWidth()) #Gets windows width
h = float(getHeight()) #Gets windows Height
w *= scaled 
h *= (scaled/1.3)

moveX = w/2
moveY =h/2

resize(w, h)

def changeColor(roygbpp):
    if roygbpp == "red":
        return"orange"
    elif roygbpp == "orange":
        return "yellow"
    elif roygbpp == "yellow":
        return "green"
    elif roygbpp == "green":
        return "blue"
    elif roygbpp == "blue":
        return "purple"
    elif roygbpp == "purple":
        return "red"

def drawBlob(x, y, size):
    setOutline("purple")
    setFill("green")
    ellipse(x, y, size, size)
    ellipse(x-(size/2), y-(size/2), size/1.5, size/1.5)
    ellipse(x+(size/2), y-(size/2), size/1.5, size/1.5)
    ellipse(x-(size/2), y+(size/2), size/1.5, size/1.5)
    ellipse(x+(size/2), y+(size/2), size/1.5, size/1.5)


import time

while True: #creates an infinite loop
    count = 0
    roygbpp = "purple"
    while count < 20:
        print("TICK",count)
        time.sleep(0.5)   # wait _ seconds
        roygbpp = changeColor(roygbpp)
        background(roygbpp)
        count += 1
    break
#background("white")
#screen.setworldcoordinates(0, 0, 1500, 800)