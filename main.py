import io
from keras.models import load_model
from PIL import Image
import numpy as np
import tensorflow as tf
from flask import Flask, jsonify, request

THRESHOLD = 0.5

def preprocess_image(img, target_size=(224, 224)):
    # 画像を読み込む
    img = img.resize(target_size)
    img_array = np.array(img)

    # 画像を前処理する
    img_array = img_array[np.newaxis, ...]

    return img_array

def predict(model, image):
    image_array = preprocess_image(image)

    # 予測を行う
    predictions = model.predict(image_array)
    predictions = predictions.flatten()
    predictions = tf.nn.sigmoid(predictions)

    score = predictions.numpy()[0]

    # 予測結果を0または1に変換
    predictions = tf.where(predictions < THRESHOLD, 0, 1)

    index = predictions.numpy()[0]

    return index, score

# Load the model
model = load_model("./keras_model_1762641054.keras", compile=False)

# Load the labels
class_names = open("./labels.txt", "r").readlines()

app = Flask(__name__)

@app.route('/', methods=['POST'])
def index():
    # リクエストから画像ファイルを取得
    if 'image' not in request.files:
        data = {
            "status": "error",
            "message": "no image file in request"
        }
        return jsonify(data), 400

    file = request.files['image']

    if file.filename == '':
        data = {
            "status": "error",
            "message": "no selected file"
        }
        return jsonify(data), 400

    try:
        # 画像を読み込んでRGBに変換
        image = Image.open(io.BytesIO(file.read())).convert("RGB")

        # 予測を実行
        index, score = predict(model, image)
        class_name = class_names[index][2:].strip()

        data = {
            "status": "ok",
            "class_name": class_name,
            "score": float(score)
        }
        return jsonify(data), 200

    except Exception as e:
        data = {
            "status": "error",
            "message": f"failed to process image: {str(e)}"
        }
        return jsonify(data), 422

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
