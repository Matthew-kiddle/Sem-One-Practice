#Matthew Kiddle
#UCID: 30329983
# Tutorial: 03

from SimpleGraphics import*

#Function performs/calls needed functions and actions
#No Parameters
#No Return Value
def main() :
	image_One, image_Two, userChoice = handleInput()
	imageOne = loadImage(image_One)
	imageTwo = loadImage(image_Two)
	resize(getWidth(imageOne), getHeight(imageOne))

	if userChoice == 1:#Combine Whole Images
		newImage = combineAll(imageOne, imageTwo)
		drawImage(newImage, 0, 0)

	else :#Horizontal or Vertical Blend
		newImage = combineParts(imageOne, imageTwo, userChoice)
		drawImage(newImage, 0, 0)

# Get and handle the input from user
# No parameters
# Return 3 values -> Both images imputed and choice of blend
def handleInput():
	imageOne = input("Enter name of your first image:")
	imageTwo = input("Enter name of your second image:")
	userChoice = 0
	while userChoice not in (1,2,3):
		userChoice = int(input(
			"Choose one of the following options:\n" 
            "1 - combine two whole images\n"
            "2 - blend horizontally\n"
            "3 - blend vertically"))
	return imageOne, imageTwo, userChoice

#Function used to blend avg color between two images
#Parameters = 4: Input both of users images, coordinates of selected pixel being blended
#Return = 3: RGB values of the given pixel
def blendPixel(imageOne, imageTwo, x, y):
	redValue, greenValue, blueValue = getPixel(imageOne, x, y)
	redValue2, greenValue2, blueValue2 = getPixel(imageTwo, x, y)
	#Gather average between two values of each color
	redValue = (redValue + redValue2) // 2
	greenValue = (greenValue + greenValue2) // 2
	blueValue = (blueValue + blueValue2) // 2
	return(redValue, greenValue, blueValue)

#Function combines two images
#Parameters = 2: Input both of users images
#Return = 1: combined image created
def combineAll(imageOne, imageTwo):
	newImage = createImage(getWidth(imageOne), getHeight(imageOne))
	#Loop through pixel by pixel of both images and blend them together
	for x in range(getWidth(imageOne)):
		for y in range(getHeight(imageOne)):
			redValue, greenValue, blueValue = blendPixel(imageOne, imageTwo, x, y)
			putPixel(newImage, x, y, redValue, greenValue, blueValue)	
	return(newImage)

#Function combines parts of the users images
#Parameters = 3: Both of the users images, choice of blend
#Return the final image
def combineParts(imageOne, imageTwo, userChoice):
	newImage = createImage(getWidth(imageOne), getHeight(imageOne))
	if userChoice == 2:#Horizontal Blend
		for x in range(getWidth(imageOne)):
			for y in range(getHeight(imageOne)//2 - 50):#Loop through part of height of imageOne
				redValue, greenValue, blueValue = getPixel(imageOne, x, y)
				putPixel(newImage, x, y, redValue, greenValue, blueValue)
			
			for y in range(getHeight(imageOne)//2 - 50, getHeight(imageOne)//2 + 50):#Blend of both images in horizontal strip
				redValue, greenValue, blueValue = blendPixel(imageOne, imageTwo, x, y)
				putPixel(newImage, x, y, redValue, greenValue, blueValue)
			
			for y in range(getHeight(imageOne)//2 + 50, getHeight(imageOne)):#Loop through part of height of imageTwo
				redValue, greenValue, blueValue = getPixel(imageTwo, x, y)
				putPixel(newImage, x, y, redValue, greenValue, blueValue)

	else:#Vertical blend
		for y in range(getHeight(imageOne)):#Loop through each pixel in height of image

			for x in range(getWidth(imageOne)//2 - 50):#Loop through part ofwidth of imageOne
				redValue, greenValue, blueValue = getPixel(imageOne, x, y)
				putPixel(newImage, x, y, redValue, greenValue, blueValue)

			for x in range(getWidth(imageOne)//2 - 50, getWidth(imageOne)//2 + 50):#Blend of both images in vertical strip
				redValue, greenValue, blueValue = blendPixel(imageOne, imageTwo, x, y)
				putPixel(newImage, x, y, redValue, greenValue, blueValue)

			for x in range(getWidth(imageOne)//2 + 50, getWidth(imageOne)):#Loop through part ofwidth of imageTwo
				redValue, greenValue, blueValue = getPixel(imageTwo, x, y)
				putPixel(newImage, x, y, redValue, greenValue, blueValue)
	return(newImage)

main()