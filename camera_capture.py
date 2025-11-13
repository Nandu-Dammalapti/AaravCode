import cv2
import time

def test_camera():
    """
    Test camera access with multiple fallback strategies
    """
    # Try different camera indices (0, 1, 2)
    for camera_index in range(3):
        print(f"\nTrying camera index {camera_index}...")

        # Try different backends
        backends = [
            (cv2.CAP_V4L2, "V4L2"),  # Video4Linux2 (Linux)
            (cv2.CAP_ANY, "ANY"),    # Auto-detect
        ]

        for backend, backend_name in backends:
            print(f"  Testing with {backend_name} backend...")
            cap = cv2.VideoCapture(camera_index, backend)

            if not cap.isOpened():
                print(f"    Could not open camera with {backend_name} backend")
                continue

            # IMPORTANT: Add delay after opening camera
            # Some cameras need time to initialize
            time.sleep(0.5)

            # Set camera properties to ensure it's properly initialized
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            cap.set(cv2.CAP_PROP_FPS, 30)

            # Try reading a few frames (sometimes first frames fail)
            for attempt in range(5):
                ret, frame = cap.read()
                if ret:
                    print(f"    ✓ Success! Camera {camera_index} with {backend_name} backend works!")
                    print(f"      Frame shape: {frame.shape}")

                    # Start the main loop
                    print("\nPress 'q' to quit")
                    while True:
                        ret, frame = cap.read()
                        if not ret:
                            print("Error: Lost connection to camera")
                            break

                        # Add frame counter for debugging
                        cv2.putText(frame, f"Camera {camera_index} - {backend_name}",
                                   (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

                        cv2.imshow('Camera Feed', frame)

                        if cv2.waitKey(1) & 0xFF == ord('q'):
                            break

                    cap.release()
                    cv2.destroyAllWindows()
                    return True

                # Wait a bit before retrying
                time.sleep(0.1)

            print(f"    Failed to read frames after {attempt + 1} attempts")
            cap.release()

    print("\n❌ Could not access any camera. Troubleshooting tips:")
    print("   1. Check if camera is being used by another application")
    print("   2. Check camera permissions (on Linux: ls -l /dev/video*)")
    print("   3. Try: sudo usermod -a -G video $USER (then log out/in)")
    print("   4. Check if camera drivers are installed properly")
    return False

if __name__ == "__main__":
    test_camera()
