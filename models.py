from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # Admin, Hospital Staff, Analyst
    full_name = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Department(db.Model):
    __tablename__ = 'departments'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)
    floor = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Doctor(db.Model):
    __tablename__ = 'doctors'
    
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20))
    specialization = db.Column(db.String(100), nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'))
    years_of_experience = db.Column(db.Integer)
    license_number = db.Column(db.String(50), unique=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    department = db.relationship('Department', backref='doctors', foreign_keys=[department_id])

class Patient(db.Model):
    __tablename__ = 'patients'
    
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    date_of_birth = db.Column(db.Date, nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    email = db.Column(db.String(120))
    phone = db.Column(db.String(20), nullable=False)
    address = db.Column(db.Text)
    blood_type = db.Column(db.String(5))
    insurance_provider = db.Column(db.String(100))
    insurance_number = db.Column(db.String(50))
    emergency_contact_name = db.Column(db.String(100))
    emergency_contact_phone = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Admission(db.Model):
    __tablename__ = 'admissions'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    admission_date = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    discharge_date = db.Column(db.DateTime)
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'), nullable=False)
    admitting_doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    room_number = db.Column(db.String(20))
    bed_number = db.Column(db.String(10))
    admission_type = db.Column(db.String(50))  # Emergency, Scheduled, Transfer
    status = db.Column(db.String(20), default='Active')  # Active, Discharged, Transferred
    primary_diagnosis = db.Column(db.Text)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    patient = db.relationship('Patient', backref='admissions', foreign_keys=[patient_id])
    department = db.relationship('Department', backref='admissions', foreign_keys=[department_id])
    doctor = db.relationship('Doctor', backref='admissions', foreign_keys=[admitting_doctor_id])

class Diagnosis(db.Model):
    __tablename__ = 'diagnoses'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    admission_id = db.Column(db.Integer, db.ForeignKey('admissions.id'))
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    diagnosis_code = db.Column(db.String(20))  # ICD-10 code
    diagnosis_name = db.Column(db.String(200), nullable=False)
    diagnosis_date = db.Column(db.DateTime, default=datetime.utcnow)
    description = db.Column(db.Text)
    severity = db.Column(db.String(20))  # Mild, Moderate, Severe, Critical
    is_chronic = db.Column(db.Boolean, default=False)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    patient = db.relationship('Patient', backref='diagnoses', foreign_keys=[patient_id])
    admission = db.relationship('Admission', backref='diagnoses', foreign_keys=[admission_id])
    doctor = db.relationship('Doctor', backref='diagnoses', foreign_keys=[doctor_id])

class PatientFeedback(db.Model):
    __tablename__ = 'patient_feedback'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    admission_id = db.Column(db.Integer, db.ForeignKey('admissions.id'))
    rating = db.Column(db.Integer, nullable=False)  # 1-5 stars
    feedback_text = db.Column(db.Text)
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'))
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'))
    feedback_date = db.Column(db.DateTime, default=datetime.utcnow)
    category = db.Column(db.String(50))  # Staff, Facilities, Treatment, Communication
    is_anonymous = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    patient = db.relationship('Patient', backref='feedback', foreign_keys=[patient_id])
    admission = db.relationship('Admission', backref='feedback', foreign_keys=[admission_id])
    department = db.relationship('Department', backref='feedback', foreign_keys=[department_id])
    doctor = db.relationship('Doctor', backref='feedback', foreign_keys=[doctor_id])

class Revenue(db.Model):
    __tablename__ = 'revenue'
    
    id = db.Column(db.Integer, primary_key=True)
    admission_id = db.Column(db.Integer, db.ForeignKey('admissions.id'))
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'))
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'))
    date = db.Column(db.DateTime, default=datetime.utcnow)
    amount = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50))  # Room Charges, Lab Tests, Surgery, Medication, Consultation
    payment_method = db.Column(db.String(50))  # Insurance, Cash, Card
    insurance_claimed = db.Column(db.Boolean, default=False)
    insurance_amount = db.Column(db.Float)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    admission = db.relationship('Admission', backref='revenue', foreign_keys=[admission_id])
    patient = db.relationship('Patient', backref='revenue', foreign_keys=[patient_id])
    department = db.relationship('Department', backref='revenue', foreign_keys=[department_id])
