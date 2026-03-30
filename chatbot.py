def chatbot():
    print(" Simple Chatbot (type 'bye' to exit)")

    while True:
        user_input = input("You: ").lower()

        if user_input in ["hello", "hi"]:
            print("Bot: Hi there! ")

        elif user_input in ["how are you"]:
            print("Bot: I'm doing great! Thanks for asking ")

        elif user_input in ["your name"]:
            print("Bot: I'm CodeAlpha Chatbot ")

        elif user_input in ["bye", "exit"]:
            print("Bot: Goodbye! Have a nice day ")
            break

        else:
            print("Bot: Sorry, I didn't understand that.")

chatbot()