prompt = "\nTell me something, and I'll repeat it back to you."
prompt += "\nEnter 'quit' to end the program: "

message = ""
while message.lower().strip() != 'quit':
    message = input(prompt)
    if message.lower().strip() != "quit":
        print(message)