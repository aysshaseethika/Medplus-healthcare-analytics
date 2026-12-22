from datetime import datetime, timedelta
from app import create_app
from backend.models.models import db, User, Patient, Admission, Department, Doctor, Diagnosis, PatientFeedback, Revenue
import random

def seed_database():
    app = create_app()
    
    with app.app_context():
        # Clear existing data
        db.drop_all()
        db.create_all()
        
        # Create Users
        users = [
            User(username='admin', email='admin@medplus.com', full_name='System Administrator', role='Admin'),
            User(username='staff1', email='staff@medplus.com', full_name='Sarah Johnson', role='Hospital Staff'),
            User(username='analyst1', email='analyst@medplus.com', full_name='Michael Chen', role='Analyst'),
        ]
        for user in users:
            user.set_password('password123')
            db.session.add(user)
        
        # Create Departments
        departments_data = [
            ('Emergency', 'Emergency care and trauma services', 1),
            ('Cardiology', 'Heart and cardiovascular care', 2),
            ('Neurology', 'Brain and nervous system treatment', 3),
            ('Orthopedics', 'Bone and joint treatment', 4),
            ('Pediatrics', 'Child healthcare', 5),
            ('Oncology', 'Cancer treatment', 6),
            ('General Surgery', 'Surgical procedures', 2),
            ('Internal Medicine', 'General medical care', 3),
        ]
        departments = []
        for name, desc, floor in departments_data:
            dept = Department(name=name, description=desc, floor=floor)
            db.session.add(dept)
            departments.append(dept)
        
        db.session.commit()
        
        # Create Doctors
        specializations = ['Cardiologist', 'Neurologist', 'Orthopedic Surgeon', 'Pediatrician', 
                          'Oncologist', 'General Surgeon', 'Internist', 'Emergency Physician']
        first_names = ['James', 'Emily', 'Robert', 'Lisa', 'David', 'Jennifer', 'Michael', 'Sarah', 
                      'William', 'Amanda', 'John', 'Jessica', 'Richard', 'Stephanie', 'Joseph', 'Nicole']
        last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 
                     'Rodriguez', 'Martinez', 'Hernandez', 'Lopez', 'Gonzalez', 'Wilson', 'Anderson', 'Thomas']
        
        doctors = []
        for i in range(20):
            dept = random.choice(departments)
            doctor = Doctor(
                first_name=random.choice(first_names),
                last_name=random.choice(last_names),
                email=f'doctor{i+1}@medplus.com',
                phone=f'+1-555-{random.randint(100,999)}-{random.randint(1000,9999)}',
                specialization=random.choice(specializations),
                department_id=dept.id,
                years_of_experience=random.randint(2, 30),
                license_number=f'LIC-{random.randint(10000,99999)}'
            )
            db.session.add(doctor)
            doctors.append(doctor)
        
        db.session.commit()
        
        # Create Patients
        blood_types = ['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-']
        genders = ['Male', 'Female']
        insurance_providers = ['Blue Cross', 'Aetna', 'United Healthcare', 'Cigna', 'Medicare', 'Humana']
        
        patients = []
        for i in range(50):
            dob = datetime.now() - timedelta(days=random.randint(6570, 29200))  # 18-80 years old
            patient = Patient(
                first_name=random.choice(first_names),
                last_name=random.choice(last_names),
                date_of_birth=dob,
                gender=random.choice(genders),
                email=f'patient{i+1}@example.com',
                phone=f'+1-555-{random.randint(100,999)}-{random.randint(1000,9999)}',
                address=f'{random.randint(100,9999)} Main St, City {random.randint(1,50)}',
                blood_type=random.choice(blood_types),
                insurance_provider=random.choice(insurance_providers),
                insurance_number=f'INS-{random.randint(100000,999999)}',
                emergency_contact_name=f'{random.choice(first_names)} {random.choice(last_names)}',
                emergency_contact_phone=f'+1-555-{random.randint(100,999)}-{random.randint(1000,9999)}'
            )
            db.session.add(patient)
            patients.append(patient)
        
        db.session.commit()
        
        # Create Admissions
        admission_types = ['Emergency', 'Scheduled', 'Transfer']
        statuses = ['Active', 'Discharged', 'Transferred']
        
        for i in range(80):
            patient = random.choice(patients)
            dept = random.choice(departments)
            doctor = random.choice(doctors)
            admission_date = datetime.now() - timedelta(days=random.randint(0, 60))
            
            status = random.choice(statuses)
            discharge_date = None
            if status == 'Discharged':
                discharge_date = admission_date + timedelta(days=random.randint(1, 14))
            
            admission = Admission(
                patient_id=patient.id,
                admission_date=admission_date,
                discharge_date=discharge_date,
                department_id=dept.id,
                admitting_doctor_id=doctor.id,
                room_number=f'{random.randint(100,400)}',
                bed_number=str(random.randint(1, 4)),
                admission_type=random.choice(admission_types),
                status=status,
                primary_diagnosis=random.choice(['Pneumonia', 'Fracture', 'Appendicitis', 'Stroke', 'Heart Attack', 
                                                'Diabetes', 'Hypertension', 'Infection', 'Cancer', 'Trauma']),
                notes='Standard admission protocol followed.'
            )
            db.session.add(admission)
        
        db.session.commit()
        
        # Create Diagnoses
        icd_codes = {
            'Pneumonia': 'J18.9',
            'Fracture': 'S52.9',
            'Appendicitis': 'K35.8',
            'Stroke': 'I63.9',
            'Heart Attack': 'I21.9',
            'Diabetes': 'E11.9',
            'Hypertension': 'I10',
            'Infection': 'A49.9',
            'Cancer': 'C80.1',
            'Trauma': 'T07'
        }
        severities = ['Mild', 'Moderate', 'Severe', 'Critical']
        
        admissions = Admission.query.all()
        for admission in random.sample(admissions, 60):
            diagnosis = Diagnosis(
                patient_id=admission.patient_id,
                admission_id=admission.id,
                doctor_id=admission.admitting_doctor_id,
                diagnosis_code=icd_codes.get(admission.primary_diagnosis, 'R99'),
                diagnosis_name=admission.primary_diagnosis,
                description=f'Patient diagnosed with {admission.primary_diagnosis.lower()}',
                severity=random.choice(severities),
                is_chronic=random.choice([True, False]),
                notes='Diagnosis confirmed through examination and tests.'
            )
            db.session.add(diagnosis)
        
        db.session.commit()
        
        # Create Patient Feedback
        categories = ['Staff', 'Facilities', 'Treatment', 'Communication']
        feedback_texts = [
            'Excellent care provided by the nursing staff.',
            'The facilities were clean and well-maintained.',
            'Doctor was very attentive and explained everything clearly.',
            'Waiting time was longer than expected.',
            'Great experience overall, would recommend.',
            'Staff was professional and courteous.',
            'Room was comfortable and clean.',
            'Treatment was effective and timely.',
            'Communication could be improved.',
            'Outstanding service from admission to discharge.'
        ]
        
        for admission in random.sample(admissions, 40):
            feedback = PatientFeedback(
                patient_id=admission.patient_id,
                admission_id=admission.id,
                rating=random.randint(3, 5),
                feedback_text=random.choice(feedback_texts),
                department_id=admission.department_id,
                doctor_id=admission.admitting_doctor_id,
                category=random.choice(categories),
                is_anonymous=random.choice([True, False])
            )
            db.session.add(feedback)
        
        db.session.commit()
        
        # Create Revenue Records
        revenue_categories = ['Room Charges', 'Lab Tests', 'Surgery', 'Medication', 'Consultation']
        payment_methods = ['Insurance', 'Cash', 'Card']
        
        for admission in random.sample(admissions, 70):
            num_records = random.randint(1, 4)
            for _ in range(num_records):
                amount = random.uniform(100, 5000)
                insurance_claimed = random.choice([True, False])
                insurance_amount = amount * 0.8 if insurance_claimed else 0
                
                revenue = Revenue(
                    admission_id=admission.id,
                    patient_id=admission.patient_id,
                    department_id=admission.department_id,
                    amount=amount,
                    category=random.choice(revenue_categories),
                    payment_method=random.choice(payment_methods),
                    insurance_claimed=insurance_claimed,
                    insurance_amount=insurance_amount,
                    notes='Standard billing'
                )
                db.session.add(revenue)
        
        db.session.commit()
        
        print("Database seeded successfully!")
        print(f"Users: {User.query.count()}")
        print(f"Departments: {Department.query.count()}")
        print(f"Doctors: {Doctor.query.count()}")
        print(f"Patients: {Patient.query.count()}")
        print(f"Admissions: {Admission.query.count()}")
        print(f"Diagnoses: {Diagnosis.query.count()}")
        print(f"Feedback: {PatientFeedback.query.count()}")
        print(f"Revenue Records: {Revenue.query.count()}")

if __name__ == '__main__':
    seed_database()
