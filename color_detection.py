import cv2
import numpy as np

# Start webcam
cap = cv2.VideoCapture(0) #0 is built-in webcam, change to 1 for external

while True:
    # Read frame from webcam
    ret, frame = cap.read() #takes 30 photos per second

    # Convert BGR to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV) #hsv because it is easier to define color ranges in HSV than in BGR

    # Black color range
    lower_black = np.array([0, 0, 0])
    upper_black = np.array([180, 255, 50])

    # Create mask
    mask = cv2.inRange(hsv, lower_black, upper_black)

    # Find contours
    contours, _ = cv2.findContours(
        mask,
        cv2.RETR_TREE,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # Draw rectangle around red object
    for contour in contours:
        area = cv2.contourArea(contour)

        if area > 500:
            x, y, w, h = cv2.boundingRect(contour)

            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                "Black   Object",
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

    # Show webcam
    cv2.imshow("Color Detection", frame)
    cv2.imshow("Mask", mask)

    # Press q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()