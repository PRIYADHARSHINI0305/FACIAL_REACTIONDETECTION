from flask import Flask, render_template, request, jsonify
from utils.analyze import detect_emotion

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    image_data = data['image'].split(',')[1]  # Remove the base64 prefix
    emotion = detect_emotion(image_data)
    return jsonify({'emotion': emotion})

if __name__ == '__main__':
    app.run(debug=True)
