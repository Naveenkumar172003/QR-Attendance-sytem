from flask import Flask, render_template, redirect, url_for, request
import cv2
import os
from datetime import datetime
from openpyxl import Workbook, load_workbook

app = Flask(__name__)

# File to store attendance
EXCEL_FILE = "attendance.xlsx"

# Ensure Excel file exists
def init_excel():
    if not os.path.exists(EXCEL_FILE):
        wb = Workbook()
        ws = wb.active
        ws.title = "Attendance"
        ws.append(["Student ID", "Name", "Timestamp"])
        wb.save(EXCEL_FILE)

# Log attendance in Excel
def log_attendance(student_id, name):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    wb = load_workbook(EXCEL_FILE)
    ws = wb.active
    ws.append([student_id, name, timestamp])
    wb.save(EXCEL_FILE)

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/scan', methods=['POST'])
def scan():
    cap = cv2.VideoCapture(0)
    detector = cv2.QRCodeDetector()

    found = False
    student_name = ""

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        data, bbox, _ = detector.detectAndDecode(frame)
        if data:
            try:
                student_id, student_name = data.split(",")
                student_id = student_id.strip()
                student_name = student_name.strip()
                log_attendance(student_id, student_name)
                print(f"✅ Marked attendance for {student_name} ({student_id})")
                found = True
                break
            except ValueError:
                print("❌ Invalid QR data format.")
                break

        cv2.imshow("Scanning QR Code - Press Q to quit", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    if found:
        return redirect(url_for('success_page', student_name=student_name))
    else:
        return redirect(url_for('index'))

@app.route('/success')
def success_page():
    student_name = request.args.get('student_name', 'Student')
    return render_template("redirect.html", student_name=student_name)
@app.route('/qrcodes')
def show_qrcodes():
    files = os.listdir('qrcodes')
    return render_template('qrcodes.html', files=files)

@app.route('/attendance')
def attendance():
    wb = load_workbook(EXCEL_FILE)
    ws = wb.active

    # Read rows into list of dicts
    records = []
    for row in ws.iter_rows(min_row=2, values_only=True):  # Skip header
        student_id, name, timestamp = row
        records.append({
            "student_id": student_id,
            "name": name,
            "timestamp": timestamp
        })

    return render_template("attendance.html", records=records)

if __name__ == "__main__":
    init_excel()
    app.run(debug=True)
