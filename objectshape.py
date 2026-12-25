import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("cam not detected")
    exit()

while True:
    ret, frame = cap.read()

    if not ret:
      break

    
    original = frame

    
    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    # 3. Apply Gaussian Blur
    blurred = cv2.GaussianBlur(
        frame,
        (15, 15),
        0
    )

    # 4. Resize image
    resized = cv2.resize(
        frame,
        (400, 300)
    )

    # Display all versions
    cv2.imshow("Original", original)
    cv2.imshow("Grayscale", gray)
    cv2.imshow("Blurred", blurred)
    cv2.imshow("Resized", resized)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()




