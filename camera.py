import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("cant open camera")
    exit()

print("camera started successfully")
print("press Q to quit cam")

while True:

    ret, frame = cap.read()
    print("Frame shape:", frame.shape)
    print("Data type:", frame.dtype)

    if not ret:
        print("Unable to capture frame")
        break

    cv2.imshow("Live Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()

print("Camera closed successfully!")
    



