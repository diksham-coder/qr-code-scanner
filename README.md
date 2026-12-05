# Webcam QR Code Scanner

A Python desktop scanner that uses OpenCV for webcam capture and pyzbar to decode QR codes and barcodes. It displays detected payloads in the camera preview and records scans in a timestamped CSV.

![Scanner demo using generated QR codes. The preview detects two codes, and repeat frames leave the CSV at two rows.](docs/scanner-demo.gif)

The demo uses generated frames to show multi-code detection and duplicate handling.

## Run on Windows

Install Python 3.12 and make sure your webcam is available. In PowerShell:

```powershell
git clone https://github.com/diksham-coder/qr-code-scanner.git
cd qr-code-scanner
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

If pyzbar reports a DLL load error, install the [Microsoft Visual C++ 2013 Redistributable](https://www.microsoft.com/en-us/download/details.aspx?id=40784) that matches your Python installation. Use x64 for 64-bit Python.

## Use the scanner

- Hold one or more codes in view. The preview labels each detected code and shows the number of unique payloads scanned in this session.
- Open `scan_history.csv` in the project folder after the first scan. It contains the code type, decoded data, and local timestamp. Long preview labels are shortened, and unsupported characters are escaped for display. The terminal and CSV contain the full decoded text.
- Each payload is logged once per run. Restarting the scanner resets the unique count, and new rows are appended to the same CSV.
- Press **Q** in the preview window to quit.
