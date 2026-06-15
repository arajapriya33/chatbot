from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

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

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get_response', methods=['POST'])
def get_response():
    user_input = request.json.get('message', '')
    clean_input = user_input.lower().strip()

    if 'name' in clean_input:
        reply = "My name is DecodeBot!"
    else:
        reply = responses.get(clean_input, "I do not understand. Try saying 'help'.")

    return jsonify({'reply': reply})

if __name__ == '__main__':
    app.run(debug=True)