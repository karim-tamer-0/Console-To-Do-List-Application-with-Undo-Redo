import random

words = [
    "mountain", "pencil", "window", "lantern", "breeze",
    "forest", "cookie", "river", "puzzle", "blanket",
    "guitar", "planet", "library", "sandwich", "rocket",
    "bicycle", "tunnel", "feather", "notebook", "cloud"
]

randomWord = random.choice(words)
percentageDiff=0
isEnd = True
numOfAttempts=0
guessedLetters={}
guessedLettersInGeneral={}

print("\nHello and welcome to Hangman Unleashed!\n")

while isEnd:
    percentageDiff = input("What percentage of difficulty do you want? (25, 50, 75, 100): ")
    if percentageDiff.isdigit():
        percentageDiff = int(percentageDiff)
        if percentageDiff < 0 or percentageDiff == 0:
            continue
        elif percentageDiff == 25:
            numOfAttempts = 3
            break
        elif percentageDiff == 50:
            numOfAttempts = 3
            break
        elif percentageDiff == 75:
            numOfAttempts = 4
            break
        elif percentageDiff == 100:
            numOfAttempts = 5
            break
        else:print("INVALID INPUT! Enter a valid percentage.")
    else:print("INVALID INPUT")


hiddenLettersCalc=(percentageDiff*len(randomWord))//100

indices = list(range(len(randomWord)))
hiddenLettersIndex = random.sample(indices, hiddenLettersCalc)
hiddenLetters=""
wordToBeGuessed=""
replacement = '_'

for i in range(len(randomWord)):
    if i in hiddenLettersIndex:
        hiddenLetters += randomWord[i]


for i in range(len(randomWord)):
    if i in hiddenLettersIndex:
        wordToBeGuessed += replacement
    else:
        wordToBeGuessed += randomWord[i]

print("The word to be guessed is "+ '"' +wordToBeGuessed+ '"')

while numOfAttempts!=0:
    userInput=input("Guess a letter: ")
    if len(userInput) == 1 and userInput.isalpha():
        if userInput in guessedLetters.keys():
            print("You already guessed that letter!")
        elif userInput in hiddenLetters:
            guessedLetters[userInput]=1
            guessedLettersInGeneral[userInput] = 1
            print("CORRECT!")
            sortedDict = dict(sorted(guessedLettersInGeneral.items()))
            print("\nThe letters you guessed before are:")
            for i, letter in enumerate(sortedDict.keys()):
                print(f'{(i + 1)}: {letter}')
            if all(letter in guessedLetters for letter in hiddenLetters):
                print("\nCONGRATULATIONS! You guessed the word! it was "+'"'+randomWord+'" :)')
                print("Thank you for playing!")
                break
        else:
            numOfAttempts -= 1
            guessedLettersInGeneral[userInput] = 1
            print("You guessed the wrong letter!")
            sortedDict = dict(sorted(guessedLettersInGeneral.items()))
            print("\nThe letters you guessed before are:")
            for i, letter in enumerate(sortedDict.keys()):
                print(f'{(i + 1)}: {letter}')
            continue
    else:print("INVALID INPUT! Please enter exactly one letter (A-Z).")


if numOfAttempts==0:
    print("\nGAME OVER, you didn't guess the word! :(")
    print("The word was "+'"'+randomWord+'"')
    print("Thank you for playing!")

