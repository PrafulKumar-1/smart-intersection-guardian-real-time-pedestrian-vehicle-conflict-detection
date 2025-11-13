
import cv2
import numpy as np
import time

# Define a simple object detection model (replace with a real model for better accuracy)
class SimpleObjectDetector:
    def __init__(self):
        self.classes = ['person', 'car']  # Define detectable classes
        self.person_confidence_threshold = 0.6
        self.car_confidence_threshold = 0.5

    def detect(self, frame):
        # Simulate object detection with bounding boxes and confidence scores
        height, width, _ = frame.shape
        detections = []

        # Simulate pedestrian detection
        if np.random.rand() < 0.2:  # 20% chance of pedestrian
            x = int(np.random.rand() * width * 0.7)
            y = int(np.random.rand() * height * 0.7)
            w = int(np.random.rand() * (width - x) * 0.3)
            h = int(np.random.rand() * (height - y) * 0.3)
            confidence = np.random.rand()
            if confidence > self.person_confidence_threshold:
                detections.append({'class_id': 0, 'confidence': confidence, 'box': [x, y, w, h]})

        # Simulate car detection
        if np.random.rand() < 0.3:  # 30% chance of car
            x = int(np.random.rand() * width * 0.6)
            y = int(np.random.rand() * height * 0.6)
            w = int(np.random.rand() * (width - x) * 0.4)
            h = int(np.random.rand() * (height - y) * 0.4)
            confidence = np.random.rand()
            if confidence > self.car_confidence_threshold:
                detections.append({'class_id': 1, 'confidence': confidence, 'box': [x, y, w, h]})

        return detections

# Function to draw bounding boxes and labels on the frame
def draw_detections(frame, detections, class_names):
    for detection in detections:
        box = detection['box']
        class_id = detection['class_id']
        confidence = detection['confidence']
        x, y, w, h = int(box[0]), int(box[1]), int(box[2]), int(box[3])
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        label = f"{class_names[class_id]}: {confidence:.2f}"
        cv2.putText(frame, label, (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
    return frame

# Simulate conflict detection (simple proximity check)
def detect_conflict(detections):
    pedestrians = [d for d in detections if d['class_id'] == 0]
    cars = [d for d in detections if d['class_id'] == 1]

    for pedestrian in pedestrians:
        px, py, pw, ph = pedestrian['box']
        pedestrian_center_x = px + pw / 2
        pedestrian_center_y = py + ph / 2

        for car in cars:
            cx, cy, cw, ch = car['box']
            car_center_x = cx + cw / 2
            car_center_y = cy + ch / 2

            distance = np.sqrt((pedestrian_center_x - car_center_x)**2 + (pedestrian_center_y - car_center_y)**2)
            if distance < 100:  # Define a proximity threshold
                return True
    return False

# Main function
def main():
    # Initialize video capture (0 for default camera)
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open video stream.")
        return

    # Initialize object detector
    detector = SimpleObjectDetector()
    class_names = detector.classes

    while True:
        # Read frame from the video stream
        ret, frame = cap.read()
        if not ret:
            print("Error: Could not read frame.")
            break

        # Object detection
        detections = detector.detect(frame)

        # Conflict detection
        conflict = detect_conflict(detections)

        # Draw bounding boxes and labels
        frame = draw_detections(frame, detections, class_names)

        # Display conflict warning
        if conflict:
            cv2.putText(frame, "CONFLICT DETECTED!", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        # Display the resulting frame
        cv2.imshow('Intersection Guardian', frame)

        # Exit on 'q' key press
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release video capture and close windows
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()