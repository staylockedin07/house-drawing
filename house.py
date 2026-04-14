# Drawing a house using OpenCV
import cv2
import numpy as np

# Create canvas (sky background)
img = np.ones((500, 500, 3), dtype=np.uint8) * 255
img[:] = (255, 200, 100)  # light sky blue

# Ground
cv2.rectangle(img, (0, 400), (500, 500), (0, 180, 0), -1)

# House base
cv2.rectangle(img, (100, 300), (400, 500), (49, 49, 255), -1)

# Roof
pts = np.array([[100, 300], [400, 300], [250, 150]], np.int32)
cv2.fillPoly(img, [pts], (30, 30, 150))

# Door
cv2.rectangle(img, (220, 400), (280, 500), (14, 38, 110), -1)

# Windows
cv2.rectangle(img, (150, 350), (200, 400), (255, 255, 200), -1)
cv2.rectangle(img, (300, 350), (350, 400), (255, 255, 200), -1)

# Window panes
for x1, y1, x2, y2 in [
    (150, 375, 200, 375), (175, 350, 175, 400),
    (300, 375, 350, 375), (325, 350, 325, 400)
]:
    cv2.line(img, (x1, y1), (x2, y2), (0, 0, 0), 2)

# Sun
cv2.circle(img, (400, 100), 50, (0, 255, 255), -1)
for angle in range(0, 360, 30):
    x = int(400 + 70 * np.cos(np.radians(angle)))
    y = int(100 + 70 * np.sin(np.radians(angle)))
    cv2.line(img, (400, 100), (x, y), (0, 255, 255), 2)

# Clouds
clouds = [(80, 100), (250, 120)]
for cx, cy in clouds:
    cv2.circle(img, (cx, cy), 20, (255, 255, 255), -1)
    cv2.circle(img, (cx+20, cy-10), 25, (255, 255, 255), -1)
    cv2.circle(img, (cx+40, cy), 20, (255, 255, 255), -1)

# Tree
cv2.rectangle(img, (50, 350), (70, 450), (19, 69, 139), -1)
cv2.circle(img, (40, 330), 25, (0, 150, 0), -1)
cv2.circle(img, (80, 330), 25, (0, 150, 0), -1)
cv2.circle(img, (60, 300), 30, (0, 170, 0), -1)

# Borders
cv2.rectangle(img, (100, 300), (400, 500), (0, 0, 0), 2)
cv2.rectangle(img, (150, 350), (200, 400), (0, 0, 0), 2)
cv2.rectangle(img, (300, 350), (350, 400), (0, 0, 0), 2)
cv2.rectangle(img, (220, 400), (280, 500), (0, 0, 0), 2)

# Show image
cv2.imshow('House Drawing', img)
cv2.waitKey(0)
cv2.destroyAllWindows()