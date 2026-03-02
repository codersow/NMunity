import cv2
import numpy as np
import matplotlib.pyplot as plt

# Load image
img = cv2.imread("camring.jpg")   # Make sure image is in same folder
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Blur (helps circle detection)
gray = cv2.GaussianBlur(gray, (9, 9), 2)

img = cv2.imread("camring.jpg")

# Resize to manageable size
img = cv2.resize(img, (800, 800))  # Adjust if needed

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray = cv2.GaussianBlur(gray, (9, 9), 2)

# Detect circles
circles = cv2.HoughCircles(
    gray,
    cv2.HOUGH_GRADIENT,
    dp=1,
    minDist=100,
    param1=50,
    param2=30,
    minRadius=0,
    maxRadius=0
)

if circles is not None:
    circles = np.uint16(np.around(circles))

    radii = []

    # Draw detected circles
    for circle in circles[0]:
        x, y, r = circle
        radii.append(r)
        cv2.circle(img, (x, y), r, (0, 255, 0), 2)

    # Get inner and outer radius
    R_outer = max(radii)
    R_inner = min(radii)

    thickness = R_outer - R_inner

    print("Outer Radius:", R_outer)
    print("Inner Radius:", R_inner)
    print("Thickness:", thickness)

else:
    print("No circles detected")

# Show result image
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.title("Detected Circles")
plt.axis("off")
plt.show()