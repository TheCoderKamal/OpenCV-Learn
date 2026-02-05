import cv2
import numpy as np


def apply_gaussian_blur(image: np.ndarray, kernel_size: tuple = (5, 5)) -> np.ndarray:
    """
    Apply Gaussian blur to smooth/blur an image.

    Args:
        image: Input image as numpy array
        kernel_size: Size of the Gaussian kernel (must be odd numbers)

    Returns:
        Blurred image
    """
    return cv2.GaussianBlur(image, kernel_size, 0)


def apply_median_blur(image: np.ndarray, kernel_size: int = 5) -> np.ndarray:
    """
    Apply median blur to reduce noise while preserving edges.

    Args:
        image: Input image as numpy array
        kernel_size: Size of the median filter kernel (must be odd)

    Returns:
        Median blurred image
    """
    return cv2.medianBlur(image, kernel_size)


def apply_sharpening(image: np.ndarray) -> np.ndarray:
    """
    Apply sharpening filter to enhance edges in an image.

    Args:
        image: Input image as numpy array

    Returns:
        Sharpened image
    """
    kernel = np.array([
        [0, -1, 0],
        [-1, 5, -1],
        [0, -1, 0]
    ])
    return cv2.filter2D(image, -1, kernel)


def display_image(window_name: str, image: np.ndarray) -> None:
    """Display an image in a window and wait for key press."""
    cv2.imshow(window_name, image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def load_image(path: str) -> np.ndarray | None:
    """Load an image from the given path."""
    image = cv2.imread(path)
    if image is None:
        print(f"Error: Could not load image from '{path}'")
    return image


def main() -> None:
    """Main function to demonstrate image filters."""
    images = {
        "grainy": load_image("grainy_image.webp"),
        "smooth": load_image("smooth_image.webp"),
        "sharp": load_image("sharp_image.webp"),
    }

    if any(img is None for img in images.values()):
        print("One or more images could not be loaded. Please check the file paths.")
        return

    print("\nChoose a filter to apply:")
    print("1. Gaussian Blur (smoothing)")
    print("2. Median Blur (noise reduction)")
    print("3. Sharpening Filter")

    try:
        option = int(input("Enter option number: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    if option == 1:
        result = apply_gaussian_blur(images["grainy"])
        display_image("Gaussian Blur Result", result)

    elif option == 2:
        result = apply_median_blur(images["smooth"])
        display_image("Median Blur Result", result)

    elif option == 3:
        result = apply_sharpening(images["sharp"])
        display_image("Sharpened Result", result)

    else:
        print("Invalid option selected.")


if __name__ == "__main__":
    main()