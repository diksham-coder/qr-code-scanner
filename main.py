import csv
from datetime import datetime
from pathlib import Path

import cv2
from pyzbar import pyzbar

FILE_NAME = Path("scan_history.csv")
SCANNER_WINDOW = "Barcode / QR Code Scanner"


def append_scan(barcode_type, payload, timestamp):
    with FILE_NAME.open(mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if file.tell() == 0:
            writer.writerow(["Type", "Data", "Timestamp"])
        writer.writerow([barcode_type, payload, timestamp])


def draw_detection(frame, rect, barcode_type, payload):
    x, y, width, height = rect
    green = (0, 255, 0)
    cv2.rectangle(frame, (x, y), (x + width, y + height), green, 2)

    # OpenCV's built-in font needs an ASCII representation of the payload.
    preview = ascii(payload)[1:-1]
    if len(preview) > 48:
        preview = preview[:45] + "..."
    label = f"{barcode_type}: {preview}"
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 0.5
    (text_width, text_height), baseline = cv2.getTextSize(label, font, font_scale, 1)
    left = max(0, min(x, frame.shape[1] - text_width - 8))
    bottom = max(text_height + baseline + 6, y - 4)
    top = bottom - text_height - baseline - 6
    cv2.rectangle(frame, (left, top), (left + text_width + 8, bottom), (0, 0, 0), cv2.FILLED)
    cv2.putText(frame, label, (left + 4, bottom - baseline - 3),
                font, font_scale, green, 1, cv2.LINE_AA)


def read_barcodes(frame, scanned_codes):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    for barcode in pyzbar.decode(gray):
        payload = barcode.data.decode("utf-8", errors="backslashreplace")
        if barcode.data not in scanned_codes:
            timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            append_scan(barcode.type, payload, timestamp)
            scanned_codes.add(barcode.data)
            print(f"Detected {barcode.type}: {payload} at {timestamp}")
        draw_detection(frame, barcode.rect, barcode.type, payload)


def main():
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        camera.release()
        print("Error: Could not open camera")
        return 1

    scanned_codes = set()
    print("Barcode / QR Code Scanner Started")
    print("Press 'q' to quit")
    try:
        while True:
            received, frame = camera.read()
            if not received:
                print("Error: Could not read a frame from the camera")
                return 1

            read_barcodes(frame, scanned_codes)
            cv2.putText(
                frame, f"Unique scans: {len(scanned_codes)} | Press q to quit",
                (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1, cv2.LINE_AA,
            )
            cv2.imshow(SCANNER_WINDOW, frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()

    print("Scanner closed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
