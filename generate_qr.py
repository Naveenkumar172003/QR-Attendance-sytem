import qrcode
import os

# Dictionary of student IDs and names
students = {
    "921022243001": "ajay.m",
    "921022243002": "ajay.s",
    "9210222430009": "jaya gokul.m",
    "9210222430010": "karan.s",
    "9210222430012": "naveen kumar.s",
    "9210222430014": "pari vignesh d.s",
    "9210222430015": "pranve.s",
    "9210222430017": "shandhosh.s",
    "9210222430019": "shafeek.s",
    "103": "Charlie"
}

# Output folder
output_folder = "qrcodes"
os.makedirs(output_folder, exist_ok=True)

# Generate QR codes
for student_id, name in students.items():
    data = f"{student_id},{name}"
    
    # Sanitize filename (remove spaces and special characters)
    safe_name = name.replace(" ", "_").replace(".", "")
    filename = f"{student_id}_{safe_name}.png"
    
    img = qrcode.make(data)
    img.save(os.path.join(output_folder, filename))

print("✅ QR Codes generated successfully.")
