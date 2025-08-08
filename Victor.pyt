import pandas as pd
import random
from datetime import datetime, timedelta

# Sample data options
first_names = ["John", "Jane", "Mary", "Michael", "David", "Sarah", "Daniel", "Laura", "James", "Linda"]
last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Miller", "Davis", "Garcia", "Rodriguez", "Wilson"]
genders = ["Male", "Female"]
departments = ["Cardiology", "Neurology", "Orthopedics", "Pediatrics", "Emergency", "Oncology"]
diagnoses = ["Flu", "Fracture", "Heart Disease", "Migraine", "Diabetes", "Asthma"]

# Function to generate random dates
def random_date(start_year=2020, end_year=2025):
    start = datetime(start_year, 1, 1)
    end = datetime(end_year, 12, 31)
    return start + timedelta(days=random.randint(0, (end - start).days))

# Generate dataset
records = []
for patient_id in range(1, 21): # 20 patients
    first = random.choice(first_names)
    last = random.choice(last_names)
    gender = random.choice(genders)
    age = random.randint(1, 90)
    department = random.choice(departments)
    diagnosis = random.choice(diagnoses)
    admission_date = random_date()
    discharge_date = admission_date + timedelta(days=random.randint(1, 15))

    records.append({
        "PatientID": patient_id,
        "FirstName": first,
        "LastName": last,
        "Gender": gender,
        "Age": age,
        "Department": department,
        "Diagnosis": diagnosis,
        "AdmissionDate": admission_date.strftime("%Y-%m-%d"),
        "DischargeDate": discharge_date.strftime("%Y-%m-%d")
    })

# Create DataFrame
df = pd.DataFrame(records)

# Save to CSV
df.to_csv("hospital_dataset.csv", index=False)

print("Hospital dataset created successfully!")
print(df.head())