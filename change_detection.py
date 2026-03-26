import cv2
import numpy as np

def image_difference(img1, img2):
    # تحميل الصور
    image1 = cv2.imread(img1, cv2.IMREAD_GRAYSCALE)
    image2 = cv2.imread(img2, cv2.IMREAD_GRAYSCALE)
    
    # حساب الفرق بين الصور
    difference = cv2.absdiff(image1, image2)
    
    # معالجة الصورة (تحديد التغيرات الواضحة)
    _, thresh = cv2.threshold(difference, 30, 255, cv2.THRESH_BINARY)
    
    return thresh

# استدعاء الدالة
result_image = image_difference('old_image.jpg', 'new_image.jpg')
cv2.imwrite('difference_result.jpg', result_image)
