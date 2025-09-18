def chatbot():
    reply_1="hello".lower()
    reply_2="how are you".lower()
    reply_3="bye".lower()
    while True:
        message=str(input("You:")).lower()
        if message == reply_1:
            print("BOT: Hi!")
        elif message == reply_2:
            print("BOT: I'm fine, thanks!")
        elif message == reply_3:
            print("BOT: Good Bye!")
            break
        else:
            print("BOT: I don't understand.")
cb=chatbot()