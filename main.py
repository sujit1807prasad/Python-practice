#Rule Based AI Python ChatBot


import datetime
import time
time.sleep(1)

name=input("Swagat h, enter your name:")

presentHour= datetime.datetime.now().hour

if 5<= presentHour <= 11:
    print("Good morning,", name)

elif 11<=presentHour <=17:
    print("Good afternoon,", name)

elif 17<= presentHour <=20:
    print("Good evening,", name)

else:
    print("Good night,", name)
  


print("Nameste! Welcome to Your Buddy Chatbot")
print("You Can me basic question, Type 'bye' to exit from the bot")

#Chatbot Memory Creation[ dictionary of responses]

responses={
    "hello":"Hi, welcome.How can I help you?",
    "how are you":"I am very fine. Thank you",
    "who are you":"I am smart AI chatbot",
    "motivate me":"Keep going. Every bug of your project makes you a better developer ",
    "happy":"Great to heaar that",
    "sad":"Don't be sad! Keep smiling!",
    

}

#Method/Function to get response of ChatBot

def getResponseOfBot(userQuestion):
    userQuestion= userQuestion.lower()
    for eachkey in responses:
        if eachkey in userQuestion:
            return responses[eachkey]

    return"I am not able to tell that yet.Mai jald hi ye sikh lunga"

#take user input
while True:
    userInput=input("Please ask your questuion:")
    reply=getResponseOfBot(userInput)
    print("Bot Response:", reply)

    if"bye" in userInput.lower():
        break
