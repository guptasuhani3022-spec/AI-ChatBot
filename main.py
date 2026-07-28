                                        # Rule Based AI Python ChatBot #
                            #_________________________________________________#

          

import datetime
import time
name=input("Hi👋, Enter your name:")
presentHour=datetime.datetime.now().hour

if 5 <= presentHour <= 11:
    print("Good Morning,",name)
elif 11 <= presentHour <= 17:
    print("Good afternoon,", name)
elif 17 <= presentHour <= 20:
    print("Good evening,",name)
else:
    print("Good Night,",name)

print("Namaste! Welcom to your AI ChatBot")
print("you can ask me basic question, Type 'bye' to exit from the bot")

#_________________________________________________________________________________________
#Chatbot Memory Creation[Dictionary of responses]
#_________________________________________________________________________________________
responses={
    "hello":"Hi,welcome. How can I help you?",
    "how are you":"I am very fine. Thank you",
    "who are you":" I am ChatBot, an AI assistant created by Suhani. 😊",
    "motivate me":"Keep going. Every bug of your project makes you a better developer",
    "how many colors are in a rainbow?":"There are 7 colors in a rainbow.🌈",
    "Functions kya hota h":"jakar chapter 7 padho",
    "what is python?":"Python is a simple and powerful programming language used to create websites, apps, games, and AI.",
    "oh!what is your name/":"My Name is AI ChatBot😊",
    "ok":"😊 Great! If you have another question, feel free to ask.",
    "nice":"Thank you! 😊 I'm glad you think so.",
        }

#___________________________________________________________________________________________
#Method/function to get response of ChatBot
#___________________________________________________________________________________________
def getResponseBot(userQuestion):
    userQuestion= userQuestion.lower()
    for eachkey in responses:
        if eachkey in userQuestion:
            return responses[eachkey]
    return "I am not able to tell that yat.Mai jaldi hi ye sikh lunga"

#____________________________________________________________________________________________
#Take user input
#____________________________________________________________________________________________
userInput=input("Please ask your question:")
reply=getResponseBot(userInput)
print("Bot Response:",reply)

while True:
    userInput=input("Please ask your question:")
    reply=getResponseBot(userInput)
    print("Bot response:",reply)

    if "bye" in userInput.lower():
        break






                                    #"/ok":"Thank U For Watching ⭐ & Have a Nice Day.",
