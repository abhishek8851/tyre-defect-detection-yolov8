from ultralytics import YOLO
import cv2

# Define your custom classes
class_names = ['Bulg','cuts']

# Load trained YOLO model
# model = YOLO("/home/abhishek/Downloads/Main_Combine_DataSet/runs/detect/train/weights/best.pt")
model = YOLO(r"E:\AI\tyre_detection_poc\model\best.pt")

# Run inference on an image
# results = model.predict(source=r"E:\AI\tyre_detection_poc\tyre_images\tire_damage_side_cut-57-_jpg.rf.965c86843954b51d5d8d963a0ea0a076.jpg", conf=0.25, save=False)
results = model.predict(source=r"E:\AI\tyre_detection_poc\tyre_images\TireWear_crack-216-_png_jpg.rf.1a4eaa8ca6ebdef85de9145a1deaa1bd.jpg", conf=0.25, save=False)

print(results)
# Load image with OpenCV
img = cv2.imread(r"E:\AI\tyre_detection_poc\tyre_images\TireWear_crack-216-_png_jpg.rf.1a4eaa8ca6ebdef85de9145a1deaa1bd.jpg")
# img = cv2.imread(r"E:\AI\tyre_detection_poc\tyre_images\tire_damage_side_cut-57-_jpg.rf.965c86843954b51d5d8d963a0ea0a076.jpg")
# Loop through detections
for r in results:
    boxes = r.boxes  # get all boxes
    for box in boxes:
        # Bounding box coordinates
        x1, y1, x2, y2 = map(int, box.xyxy[0])  

        # Confidence
        conf = float(box.conf[0])  

        # Class index
        cls_id = int(box.cls[0])  

        # Class name
        label = f"{class_names[cls_id]} {conf:.2f}"

        # Draw rectangle + label
        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(img, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

# Save and show output
# output_path = "/home/abhishek/Downloads/image/output.jpg"
output_path = r"E:\AI\tyre_detection_poc\outputs\output.jpg"
cv2.imwrite(output_path, img)
cv2.imshow("Detections", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

print(f"Inference complete. Results saved at {output_path}")
