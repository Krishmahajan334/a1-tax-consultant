import cv2
import numpy as np

def extract_qr(image_path, output_path):
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not read image {image_path}")
        return

    # Initialize QRCode detector
    detector = cv2.QRCodeDetector()
    
    # Detect and decode
    data, bbox, straight_qrcode = detector.detectAndDecode(img)
    
    if bbox is not None:
        print("QR Code detected!")
        # bbox is a list of points. We need a bounding rect.
        # bbox shape is (1, 4, 2) usually
        points = bbox[0]
        pts = np.array(points, dtype=int)
        
        # Get bounding box coordinates
        x, y, w, h = cv2.boundingRect(pts)
        
        # Add some padding
        padding = 20
        h_img, w_img, _ = img.shape
        
        x1 = max(0, x - padding)
        y1 = max(0, y - padding)
        x2 = min(w_img, x + w + padding)
        y2 = min(h_img, y + h + padding)
        
        # Crop
        crop_img = img[y1:y2, x1:x2]
        
        cv2.imwrite(output_path, crop_img)
        print(f"Cropped QR code saved to {output_path}")
    else:
        print("QR Code not detected using standard detector. Trying manual contour detection...")
        # Fallback: finding square contours
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (5, 5), 0)
        edged = cv2.Canny(blur, 75, 200)
        
        contours, _ = cv2.findContours(edged, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        # Assume QR code is one of the largest square-ish contours
        # This is a heuristic
        found = False
        contours = sorted(contours, key=cv2.contourArea, reverse=True)
        
        for c in contours[:5]:
            peri = cv2.arcLength(c, True)
            approx = cv2.approxPolyDP(c, 0.02 * peri, True)
            
            if len(approx) == 4:
                x, y, w, h = cv2.boundingRect(approx)
                aspect_ratio = w / float(h)
                
                # QR codes are square
                if 0.8 <= aspect_ratio <= 1.2 and w > 50: 
                    # Crop
                    padding = 10
                    x1 = max(0, x - padding)
                    y1 = max(0, y - padding)
                    x2 = min(w_img, x + w + padding)
                    y2 = min(h_img, y + h + padding)
                    crop_img = img[y1:y2, x1:x2]
                    cv2.imwrite(output_path, crop_img)
                    print(f"Cropped QR code (via contours) saved to {output_path}")
                    found = True
                    break
        
        if not found:
            print("Could not isolate QR code automatically.")

if __name__ == "__main__":
    extract_qr("qr_code.jpg", "qr_code_cropped.jpg")
