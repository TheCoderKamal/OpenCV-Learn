import cv2


def capture_and_record_video(
    camera_index: int = 0,
    output_file: str = "output_video.avi",
    fps: float = 20.0,
    codec: str = "XVID"
) -> None:
    """
    Capture video from a camera and save it to a file.

    Args:
        camera_index: Index of the camera device (default: 0 for primary webcam)
        output_file: Path to the output video file
        fps: Frames per second for the output video
        codec: FourCC codec code for video compression
    """
    video = cv2.VideoCapture(camera_index)

    if not video.isOpened():
        print(f"Error: Could not open camera {camera_index}")
        return

    frame_width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))
    print(f"Frame Width: {frame_width}, Frame Height: {frame_height}")

    fourcc = cv2.VideoWriter_fourcc(*codec)
    recorder = cv2.VideoWriter(output_file, fourcc, fps, (frame_width, frame_height))

    if not recorder.isOpened():
        print(f"Error: Could not create video writer for {output_file}")
        video.release()
        return

    print(f"Recording to '{output_file}'... Press 'q' to stop.")

    try:
        while True:
            success, frame = video.read()

            if not success:
                print("Failed to capture video frame.")
                break
            
            frame = cv2.flip(frame, 1)  # Mirror the frame
            recorder.write(frame)
            cv2.imshow("Video Feed", frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("Recording stopped by user.")
                break
    finally:
        video.release()
        recorder.release()
        cv2.destroyAllWindows()
        print("Resources released successfully.")


if __name__ == "__main__":
    capture_and_record_video()