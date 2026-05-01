import cv2

def detect_tampering(image_path):
    image = cv2.imread(image_path)

    if image is None:
        return "Image not found"

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 100, 200)

    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    suspicious_regions = 0

    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area > 500:
            suspicious_regions += 1

    if suspicious_regions > 10:
        return "Tampering Detected"
    else:
        return "No Tampering"

if __name__ == "__main__":
    result = detect_tampering("sample_pan.jpg")
    print("Result:", result)
