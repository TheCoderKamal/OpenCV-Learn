import cv2

image = cv2.imread("input_image.webp")

if image is None:
    print("image path is either not provided or wrong...")
else:
    option = input("Enter 'crop' if wanna crop or 'flip' to flip or 'rotate' to rotate: ")

    if option.lower()[:4] == "crop":
        croped_image = image[50:200, 100:400] # cropping the image with matrix slicing (row_start:row_end, col_start:col_end)
        cv2.imshow("Cropped Image", croped_image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        
    elif option.lower()[:4] == "flip":
        horizontal_flip = cv2.flip(image, 1)  # 1 for horizontal flip
        vertical_flip = cv2.flip(image, 0)    # 0 for vertical flip
        rotated_image = cv2.flip(image, -1)   # -1 for both axes flip
        cv2.imshow("Horizontal Flip", horizontal_flip)
        cv2.imshow("Vertical Flip", vertical_flip)
        cv2.imshow("Rotated Image", rotated_image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

    elif option.lower()[:6] == "rotate":
        width = image.shape[1] # shape[1] gives the width of the image
        height = image.shape[0] # shape[0] gives the height of the image
        M = cv2.getRotationMatrix2D((width//2, height//2), 145, 1) # getRotationMatrix2D(center, angle, scale)
        rotated_image = cv2.warpAffine(image, M, (width, height)) # warpAffine to apply the rotation matrix
        cv2.imshow("Rotated Image", rotated_image) 
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("wrong option selected...")