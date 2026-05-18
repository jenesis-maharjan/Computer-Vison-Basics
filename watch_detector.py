# test_webcam.py
import cv2
from ultralytics import YOLO

# Load your trained model
print("Loading model...")
model = YOLO("models/best.pt")
print("Model loaded! Starting webcam...")

# Open webcam
cap = cv2.VideoCapture(0)

# Set resolution
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

print("\n=== WATCH DETECTOR ===")
print("Press 'q' to quit")
print("Press 's' to save screenshot")
print("=====================\n")

confidence = 0.25  # Start with 25% confidence

while True:
    # Read frame
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break
    
    # Run detection
    results = model(frame, conf=confidence)
    
    # Draw bounding boxes
    annotated_frame = results[0].plot()
    
    # Get number of watches detected
    num_watches = len(results[0].boxes)
    
    # Display info on frame
    cv2.putText(annotated_frame, f"Watches: {num_watches}", (10, 30), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.putText(annotated_frame, f"Confidence: {confidence}", (10, 60), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
    
    # Show detection details
    if num_watches > 0:
        for i, box in enumerate(results[0].boxes):
            class_id = int(box.cls[0])
            class_name = ['classic', 'smart'][class_id]
            conf_val = box.conf[0]
            y_pos = 90 + (i * 25)
            cv2.putText(annotated_frame, f"{class_name}: {conf_val:.2f}", (10, y_pos), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
    
    # Show frame
    cv2.imshow('Watch Detector - Press Q to quit', annotated_frame)
    
    # Handle key presses
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('s'):
        cv2.imwrite('watch_screenshot.jpg', annotated_frame)
        print("✅ Screenshot saved as 'watch_screenshot.jpg'")
    elif key == ord('+') or key == ord('='):
        confidence = min(0.9, confidence + 0.05)
        print(f"Confidence increased to: {confidence:.2f}")
    elif key == ord('-') or key == ord('_'):
        confidence = max(0.05, confidence - 0.05)
        print(f"Confidence decreased to: {confidence:.2f}")

# Cleanup
cap.release()
cv2.destroyAllWindows()
print("\nWebcam closed")
