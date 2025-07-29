# 📷 QR Attendance System

A simple Flask-based web application that marks attendance by scanning QR codes using a webcam. It stores data in an SQLite database and supports exporting attendance records to Excel.

---

## 🚀 Features

- ✅ Scan QR codes from webcam
- ✅ Mark attendance with name, roll, date, and time
- ✅ Avoid duplicate entries (per day)
- ✅ View all attendance records
- ✅ Export records to `.xlsx`
- ✅ Generate QR codes for each student

---

## 🗂️ Project Structure


---

## 📦 Setup Instructions

### 1. 📥 Install Required Packages

```bash
pip install flask pandas openpyxl qrcode
python qr_generator.py
cd backend
python app.py
