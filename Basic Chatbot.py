def chatbot():
    print("WELCOME, to Python Chat Bot...")
    print("Type 'BYE' to Exit,")
    print("Chatbot : Hello!\n")

    while True:
        user_input = input("You : ").lower()

        if(user_input == "hello"):
            print("Chatbot : Hi!\n")
        elif(user_input == "how are you"):
            print("Chatbot : I'm fine, thanks!\n")
        elif(user_input == "bye"):
            print("Chatbot : Goodbye!\n")
            break
        else:
            print("Sorry, I don't understand that.")

#Calling the Chatbot function
chatbot()