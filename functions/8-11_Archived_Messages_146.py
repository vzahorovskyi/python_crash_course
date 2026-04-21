short_messages = ['Hi', 'Ok', 'Bye']
sent_messages = []
def show_messages(messages):
    for message in messages:
        print(message)

def send_messages(short_messages, sent_messages):
    while short_messages:
        for sent_message in short_messages:
            sent_message = short_messages.pop(0)
            print(f"'{sent_message}' message has been sent.")
            sent_messages.append(sent_message)

send_messages(short_messages[:], sent_messages)

print('Here is a list of short messages')
show_messages(short_messages)
print('Here is a list of sent messages')
show_messages(sent_messages)

