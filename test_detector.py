from detector import detect_image

image_path = "test_image.jpg"

annotated_image, detections = detect_image(image_path)

print("Detection Results:")

for item in detections:
    print(item)
