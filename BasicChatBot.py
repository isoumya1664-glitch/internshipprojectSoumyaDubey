def chatbot():
    print("=" * 40)
    print("🤖 Welcome to Smart Python Chatbot")
    print("Type 'bye' anytime to exit.")
    print("=" * 40)

    while True:
        user_input = input("\nYou: ").lower()

        if user_input in ["hello", "hi", "hey"]:
            print("Bot: Hello! Nice to meet you 😊")

        elif user_input == "what is your name":
            print("Bot: My name is Python ChatBot.")

        elif user_input == "who created you":
            print("Bot: I was created using Python programming.")

        elif user_input == "how are you":
            print("Bot: I'm doing great! Thanks for asking.")

        elif user_input == "what can you do":
            print("Bot: I can chat with you, answer simple questions, and make you smile 😄")

        elif user_input == "what is python":
            print("Bot: Python is a popular programming language used for web development, AI, automation, and more.")

        elif user_input == "what is ai":
            print("Bot: AI stands for Artificial Intelligence. It helps machines think and learn like humans.")

        elif user_input == "tell me a joke":
            print("Bot: Why do programmers prefer dark mode? Because light attracts bugs 😂")

        elif user_input == "motivate me":
            print("Bot: Keep learning and practicing daily. Small progress leads to big success 🚀")

        elif user_input in ["thanks", "thank you"]:
            print("Bot: You're welcome 😊")

        elif user_input == "bye":
            print("Bot: Bye Bye! Have a great day 👋")
            break

        else:
            print("Bot: Sorry, I don't understand that yet.")

chatbot()