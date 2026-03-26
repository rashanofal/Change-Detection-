import os
from flask import Flask, render_template, request, redirect, url_for, send_from_directory
from PIL import Image
import numpy as np

app = Flask(__name__)

# إعدادات المجلد
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload():
    if 'old_image' not in request.files or 'new_image' not in request.files:
        return "Error: Both images are required", 400

    # حفظ الصور
    old_image = request.files['old_image']
    new_image = request.files['new_image']

    old_image_path = os.path.join(app.config['UPLOAD_FOLDER'], 'old_image.jpg')
    new_image_path = os.path.join(app.config['UPLOAD_FOLDER'], 'new_image.jpg')

    old_image.save(old_image_path)
    new_image.save(new_image_path)

    # فتح الصور وتحليل الاختلافات
    old_image_data = Image.open(old_image_path).convert('L')
    new_image_data = Image.open(new_image_path).convert('L')

    old_array = np.array(old_image_data)
    new_array = np.array(new_image_data)

    # الفرق بين الصور
    difference = np.abs(new_array - old_array)
    binary_difference = (difference > 30).astype(np.uint8)

    # تصنيف الصور بألوان (0 = لم يتم التغيير، 1 = تم التغيير)
    color_map = np.zeros((binary_difference.shape[0], binary_difference.shape[1], 3), dtype=np.uint8)
    color_map[binary_difference == 0] = [0, 0, 255]  # الأزرق (لم يتم التغيير)
    color_map[binary_difference == 1] = [255, 0, 0]  # الأحمر (تم التغيير)
    classified_color_image = Image.fromarray(color_map)

    # حفظ الصور الناتجة
    result_image_path = os.path.join(app.config['UPLOAD_FOLDER'], 'difference_result.jpg')
    classified_image_path = os.path.join(app.config['UPLOAD_FOLDER'], 'classified_result.jpg')

    difference_image = Image.fromarray(difference)
    difference_image.save(result_image_path)
    classified_color_image.save(classified_image_path)

    # حساب عدد البيكسلات التي تغيرت
    changed_pixels = np.sum(binary_difference > 0)

    return render_template(
        'result.html',
        changed_pixels=changed_pixels,
        result_image='difference_result.jpg',
        classified_image='classified_result.jpg'
    )


@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


if __name__ == '__main__':
    app.run(debug=True)
