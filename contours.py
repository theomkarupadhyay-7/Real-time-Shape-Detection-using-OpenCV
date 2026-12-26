import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("cam not detected")
    exit()

while True:
    ret, frame = cap.read()    

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blurred, 50, 150)

    contours,heirarchy = cv2.findContours(
        edges, 
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    output = frame.copy()

    cv2.drawContours(output, contours, -1, (0, 255, 0), 2)


    cv2.imshow("live cam", frame)
    cv2.imshow("Edges", edges)
    cv2.imshow("Contour Detection", output)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
