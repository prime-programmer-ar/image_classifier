import os
import time  # Import the time module
from flask import Flask, request, url_for, jsonify, render_template, redirect
from werkzeug.utils import secure_filename

# TensorFlow and Keras
import tensorflow as tf
from tensorflow.keras.applications.mobilenet import MobileNet, preprocess_input, decode_predictions
from tensorflow.keras.preprocessing import image

# Image processing
import numpy as np
from major_class import MAJOR_CLASS_MAP

# --- App Initialization ---
app = Flask(__name__)

# --- Model & Helper Data Loading ---
model = MobileNet(weights='imagenet')
print("✅ Model loaded successfully!")





def get_major_class(predicted_label):
    """
    Finds a major class from the detailed prediction label.
    If no keyword is found in our map, it defaults to the top prediction itself.
    """
    label = predicted_label.lower()
    for key, major_class in MAJOR_CLASS_MAP.items():
        if key in label:
            return major_class
    
    # **THE FIX**: Instead of returning 'Object', return the formatted top prediction.
    return predicted_label.replace('_', ' ').title()

def preprocess_image(img_path):
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array_expanded = np.expand_dims(img_array, axis=0)
    return preprocess_input(img_array_expanded)

# --- Flask Routes ---
@app.route('/')
def welcome():
    return render_template('welcome.html')

@app.route('/classifier')
def classifier():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    if file:
        upload_folder = os.path.join('static', 'uploads')
        os.makedirs(upload_folder, exist_ok=True)
        filename = secure_filename(file.filename)
        filepath = os.path.join(upload_folder, filename)
        file.save(filepath)

        processed_image = preprocess_image(filepath)
        predictions = model.predict(processed_image)
        decoded = decode_predictions(predictions, top=3)[0]

        top_prediction_label = decoded[0][1]
        major_class = get_major_class(top_prediction_label)
        
        result_list = [f"{label.replace('_', ' ').title()}: {prob*100:.2f}%" for (_, label, prob) in decoded]
        
        # **THE FIX**: Add a timestamp to the URL to prevent caching
        base_url = url_for('static', filename=f'uploads/{filename}')
        image_url = f"{base_url}?v={int(time.time())}"

        return jsonify({
            'major_class': major_class,
            'predictions': result_list,
            'image_url': image_url
        })

    return jsonify({'error': 'An unexpected error occurred'}), 500

# --- Main Execution ---
if __name__ == '__main__':
    app.run(debug=True)