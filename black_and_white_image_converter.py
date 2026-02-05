import cv2

FILE_PATH = input("Give the path of your image: ")

# imread => "image read" to read the image
image = cv2.imread(FILE_PATH)

if image is not None:
    print("Image loaded successfully !")
else:
    print("ERROR: Image path is wrong !")

WANNA_SAVE = input('Write "w" to see the image and "s" to save: ')

if WANNA_SAVE.lower()[0] == "w":

    # cvtColor => "convert color" to change the color channel
    # COLOR_BGR2GRAY => color channel which we want 
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # imshow => "image show" to see the image in the window with the specified name
    cv2.imshow("Gray Image", gray)

    # waitKey => it will wait till user dont press the key in the keyboard (as the "arg" is "0")
    cv2.waitKey(0)

    # destroyAllWindows => to close all the open windows
    cv2.destroyAllWindows()

elif WANNA_SAVE.lower()[0] == "s":
    FILE_NAME = input("Enter the output file name: ")
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imshow("Gray Image", gray)

    # imwrite => "image write" it will save the image in file.
    cv2.imwrite(FILE_NAME, gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Wrong input !")
    