
import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not detected!")
    exit()

print("press Q to quit")

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # Step 1: Convert to grayscale
    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    # Step 2: Reduce noise
    blurred = cv2.GaussianBlur(
        gray,
        (5, 5),
        0
    )

    # Step 3: Detect edges
    edges = cv2.Canny(
        blurred,
        100,
        150
    )

    # Display results
    # cv2.imshow("Original", frame)
    # cv2.imshow("Grayscale", gray)
    # cv2.imshow("Blurred", blurred)
    cv2.imshow("Edge Detection", edges)


    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
