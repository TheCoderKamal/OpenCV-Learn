import cv2

image = cv2.imread("input_image.webp")

if image is None:
    raise FileNotFoundError("The image file was not found.")

else:
    option = int(input("Choose an option:\n1. Draw Circle\n2. Draw Rectangle\n3. Draw Line\n4. Write in Image\nEnter option number: "))

    if option == 1:
        height, width, _ = image.shape
        center_coordinates = (width // 2, height // 2)
        radius = 100
        color = (0, 255, 0)  # Green color in BGR
        thickness = 5

        cv2.circle(image, center_coordinates, radius, color, thickness)

        cv2.imwrite("output_image_circle.webp", image)

    elif option == 2:
        top_left = (50, 50)
        bottom_right = (200, 200)
        color = (255, 0, 0)  # Blue color in BGR
        thickness = 3

        cv2.rectangle(image, top_left, bottom_right, color, thickness)

        cv2.imwrite("output_image_rectangle.webp", image)
    
    elif option == 3:
        start_point = (0, 0)
        end_point = (image.shape[1], image.shape[0])
        color = (0, 0, 255)  # Red color in BGR
        thickness = 2

        cv2.line(image, start_point, end_point, color, thickness)

        cv2.imwrite("output_image_line.webp", image)
    elif option == 4:
        text = "Hello, OpenCV!"
        org = (50, 50)
        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 1
        color = (255, 255, 255)  # White color in BGR
        thickness = 2

        # org specifies the bottom-left corner of the text string in the image
        # cv2.LINE_AA is used for anti-aliased line type meaning that the lines will be drawn with smooth edges.
        cv2.putText(image, text, org, font, font_scale, color, thickness, cv2.LINE_AA)

        cv2.imwrite("output_image_text.webp", image)
    else:
        print("Invalid option selected.")