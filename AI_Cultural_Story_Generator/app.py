from flask import Flask, render_template, request, jsonify, send_file
from generator import StoryGenerator
import uuid
import os

app = Flask(__name__)
generator = StoryGenerator()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    story = generator.generate(
        title=data.get('title', ''),
        region=data.get('region', 'Unknown'),
        tone=data.get('tone', 'warm'),
        length=data.get('length', 'medium'),
        keywords=data.get('keywords', '')
    )
    return jsonify({'story': story})

@app.route('/download', methods=['POST'])
def download():
    data = request.json
    story = data.get('story', '')
    filename = f"story_{uuid.uuid4().hex}.txt"
    filepath = os.path.join("generated", filename)

    if not os.path.exists("generated"):
        os.makedirs("generated")

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(story)

    return send_file(filepath, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
