import cv2
import matplotlib.pyplot as plt

image = cv2.imread('example (1).jpg')

image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
plt.imshow(image_rgb)
plt.title('RGB image')
plt.show()

image_gray_img = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
plt.imshow(image_gray_img, cmap='gray')
plt.title('GrayScale image')
plt.show()

crop_image = image[100:300, 200:400]
crop_rgb = cv2.cvtColor(crop_image, cv2.COLOR_BGR2RGB)
plt.imshow(crop_rgb)
plt.title('Cropped region...')
plt.show()

crop_image2 = image[500:750, 1000:1220]
crop_rgb2 = cv2.cvtColor(crop_image2, cv2.COLOR_BGR2RGB)
plt.imshow(crop_rgb2)
plt.title('Cropped region...')
plt.show()