responses = {
    'hello': 'Hi there! How can I help you today?',
    'hi': 'Hello! What can I do for you?',
    'how are you': "I'm just a bunch of code, but I'm running smoothly!",
    'what is your name': 'I am DecodeBot, your friendly rule-based assistant.',
    'help': 'You can ask me to greet you, tell you my name, or say bye to exit.',
    'bye': 'Goodbye! Have a great day!',
    'what can you do': 'I can chat with you about basic things and answer simple questions!',
    'thanks': "You're welcome!",
    'who made you': 'I was built by an intern at DecodeLabs.'
}
print("DecodeBot: Hello! Type 'bye' to exit.")

while True:
    user_input = input("You: ")
    clean_input = user_input.lower().strip()
    if 'name' in clean_input:
        print("DecodeBot: My name is DecodeBot!")
        continue
    if clean_input == 'bye':
        print("DecodeBot: Goodbye! Have a great day!")
        break
    reply = responses.get(clean_input, "I do not understand. Try saying 'help'.")
    print("DecodeBot:", reply)