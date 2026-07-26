from flask import Flask, render_template, request, send_file
from rembg import remove
from PIL import Image
import os, uuid

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/remove-bg', methods=['POST'])
def remove_bg_api():
    file = request.files['image']
    input_path = os.path.join(UPLOAD_FOLDER, str(uuid.uuid4()) + ".png")
    output_path = os.path.join(UPLOAD_FOLDER, str(uuid.uuid4()) + ".png")
    file.save(input_path)
    with open(input_path, 'rb') as i:
        with open(output_path, 'wb') as o:
            o.write(remove(i.read()))
    return send_file(output_path)

if __name__ == '__main__':
    app.run(debug=True)