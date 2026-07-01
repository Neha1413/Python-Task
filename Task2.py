# Function to reply according to user input
def chatbot():

    print("===== Simple Chatbot =====")
    print("Type 'bye' to end the chat.\n")

    while True:

        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hi!")

        elif user == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user == "what is your name":
            print("Bot: My name is ChatBot.")

        elif user == "who made you":
            print("Bot: I was created using Python.")

        elif user == "bye":
            print("Bot: Goodbye!")
            break
        
        elif user == "what is python":
         print("Bot: Python is a programming language.")

        elif user == "who is prime minister of india":
         print("Bot: The Prime Minister of India is Narendra Modi.")

        elif user == "thank you":
         print("Bot: You're welcome!")

        elif user == "good morning":
         print("Bot: Good Morning! Have a nice day.")

        elif user == "good night":
         print("Bot: Good Night! Sweet Dreams.")
        else:
            print("Bot: Sorry, I don't understand.")

# Function Call
chatbot()