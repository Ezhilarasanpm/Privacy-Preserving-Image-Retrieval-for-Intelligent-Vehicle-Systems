from ultralytics import YOLO

def detect_event(image_path):
    model = YOLO("yolov8n.pt")  # lightweight version

    results = model(image_path)

    detected_objects = []

    for r in results:
        for box in r.boxes:
            class_id = int(box.cls[0])
            label = model.names[class_id]
            detected_objects.append(label)

    print("Detected Objects:", detected_objects)

    # Simple event logic
    if "car" in detected_objects or "truck" in detected_objects:
        print("Vehicle detected! Event Triggered!")
        return True
    else:
        print("No vehicle detected.")
        return False
