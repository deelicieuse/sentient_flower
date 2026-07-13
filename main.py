from textblob import TextBlob

trust = 0
turns = 10
status = "closed"

name = input("Hello, which apprentice are you?\n")

print(f"Welcome to the Gardemn, Apprentice {name}!")

answer = False

while not answer:
    choice = input("Are you here for your Master's flower? (yes/no) ").lower().strip()

    if choice == "yes":
        print("Great! Let's see if you can earn your Master's trust.")
        answer = True
    elif choice == "no":
        print("Oh, I see. Well, you can still earn your Master's trust by helping with the garden tasks.")
        answer = True
        exit()
    else:
        print("I didn't understand that. Please answer with 'yes' or 'no'.")

print(f"Oh, well this way then, Apprentice {name}. Do be careful with your Master's flower. It is very delicate and requires a lot of care.")

print(f"You approach the flower. It's a simple rose. Akin to what you'd see in a simple garden, but this one is special.\n However, that is the problem. It is not supposed to be like this.\nYou realize you Master's task is not as simple as it seems. You must take care of the flower and ensure it blooms properly.")

while turns > 0 and status != "bloomed":
    print(f"\n--- [Turns Left: {turns} | Flower Status: {status.upper()}] ---")

    action = input("What should I say?\n")

    analysis = TextBlob(action)
    sentiment = analysis.sentiment.polarity

    if sentiment > 0.1:
        trust += 1
        print("The flower seems to respond positively to your words. Trust increased!")
    elif sentiment < -0.1:
        trust -= 1
        print("The flower seems to respond negatively to your words. Trust decreased!")
    else:
        print("The flower seems indifferent to your words. Trust remains the same.")
        
    turns -= 1
print("The sun is setting. It's time to return to your Master")

if trust <= 0:
    status = "withered"
elif 1 <= trust <= 3:
    status = "curious"
elif 4 <= trust <= 6:
    status = "warming"
else:
    status = "bloomed"

if status == "bloomed":
    print(f"Congratulations, Apprentice {name}! Your Master's flower has bloomed beautifully. Your Master's trust in you has grown immensely.")
elif status == "withered":
    print(f"Unfortunately, Apprentice {name}, your Master's flower has withered."
else:
    print("Well. At least there's some progress.")