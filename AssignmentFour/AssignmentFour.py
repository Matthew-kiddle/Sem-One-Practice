#Matthew Kiddle
#UCID: 30329983
# Tutorial: 03

#Function calls needed functions to perform task
# Parameters none
# Return none
def main() :
    inputFile, outputFile = handleInput()
    sentences, numberOfWords, mostUsedWord, paragraphs = getDetails(inputFile)
    inputFile.close()
    outputFile = writeOutput(outputFile, paragraphs, sentences, numberOfWords, mostUsedWord)
    outputFile.close()

# Function gets user input to determine input and output files
# Parameters none
# Return 2 values -> input file and output file
def handleInput() :
    inputFile = input("Enter the name of the input file: ")
    # Gets filename whether .in included or not and creates output file name
    if inputFile[-2:] == "in" :
        outputFile = inputFile[:-2] + "out"
    else :
        outputFile = inputFile + ".out"
        inputFile = inputFile + ".in"
    return open(inputFile, "r"), open(outputFile, "w")

# Function reads file and counts needed information
# Parameters 1 -> input file
# Return 4 values -> sentences per paragraph, number of words per paragraph, most used words, number of paragraphs
def getDetails(inputFile) :
    paragraphNumber = 1
    sentences = {}
    string = ""
    wordsUsed = {}
    numberOfWords = {}
    lines = inputFile.readlines()
    #Goes through each line individually
    for line in lines :
        line = line.rstrip("\n")
        if line == "" :
            paragraphNumber += 1

        else :
            if paragraphNumber not in sentences :
                sentences[paragraphNumber] = 0
                numberOfWords[paragraphNumber] = 0

            #Goes character by character through line
            for char in line :

                #End of sentence and word
                if char in ".!?" :
                    sentences[paragraphNumber] += 1
                    if string != "" :
                        numberOfWords[paragraphNumber] += 1
                        addWord(wordsUsed, string)
                    string = ""

                #Word ends but not sentence
                elif char in ",; " :
                    if string != "" :
                        numberOfWords[paragraphNumber] += 1
                        wordsUsed = addWord(wordsUsed, string)
                    string = ""

                #Character is part of word
                else :
                    string += char
                    
    #Calls function to find most used word
    mostUsedWords = findMax(wordsUsed)
    return sentences, numberOfWords, mostUsedWords, paragraphNumber

# Function finds the most used word(s) in the text
# Parameters 1 -> dictionary of words used and times used
# Return 1 value -> dictionary of most used words and their counts
def findMax(wordsUsed) :
    maxWords = {}
    maxCount = 0
    for word in wordsUsed :
        if wordsUsed[word] > maxCount :
            maxCount = wordsUsed[word]
            maxWords.clear()
            maxWords[word] = maxCount
        elif wordsUsed[word] == maxCount :
            maxWords[word] = maxCount
    return maxWords

#Function adds or changes word value in dictionary
# Parameters 2 -> Dictionary of words used, and word being added
# Return 1 value -> updated dictionary
def addWord(wordsUsed, string) :
    string = string.casefold()
    if string not in wordsUsed :
        wordsUsed[string] = 1
    else :
        wordsUsed[string] += 1
    return wordsUsed

# Function Writes the information onto output file'
# Parameters 5 -> Outputfile, number of paragraphs, sentences per paragraph, number of words per paragraph, most used words
# Return 1 value -> output file
def writeOutput(outputFile, paragraphs, sentences, numberOfWords, mostUsedWord) :
    outputFile.write("Number of paragraphs: " + str(paragraphs) + "\n\n")
    # Writes information for each paragraph with num of sentences and words
    for paragraph in sentences :
        outputFile.write("Paragraph " + str(paragraph) + ":\n")
        outputFile.write("Number of sentences: " + str(sentences[paragraph]) + "\n")
        outputFile.write("Number of words: " + str(numberOfWords[paragraph]) + "\n\n")
    outputFile.write("Total number of words: " + str(sum(numberOfWords.values())) + "\n")
    # Writes most used word(words if multiple tie)
    for word in mostUsedWord :
        if mostUsedWord[word] == 1 :
            outputFile.write("\"" + word + "\" occurs " + str(mostUsedWord[word]) + " time\n")
        else :
            outputFile.write("\"" + word + "\" occurs " + str(mostUsedWord[word]) + " times\n")
    return outputFile

main()