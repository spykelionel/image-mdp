from PIL import Image

image  = Image.open('car_resized.jpg')
# image.show()

# # Resizing the image
# new_size = (800, 600)
# resized_image = image.resize(new_size)
# # save the image
# resized_image.save('car_resized.jpg')
# resized_image.show()

# Get image info
print(f"Image Format: {image.format}")
print(f"Image Size: {image.size}")
# print(f"Image Mode: {image.}")
# print(f"Image Mode: {image.mode}")

'''
Image manipulation outline
1. Display an image
2. Resize the image
3. Get Image information
. Create a blank image
. Rotate an image
4. Image Cropping
5. Increase/Reduce Brightness
6. Change image from rgb to grayscale

Questions:
1. How to handle batch processing for images e.g crop all images in a folder.
'''