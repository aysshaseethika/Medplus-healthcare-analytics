from datetime import datetime, timedelta
from sqlalchemy import func, and_, or_
from backend.models.models import db, Patient, Admission, Department, Doctor, Diagnosis, PatientFeedback, Revenue

class AnalyticsService:
    
    @staticmethod
    def get_hospital_overview(start_date=None, end_date=None, department_id=None):
        """
        Calculate hospital overview metrics:
        - Total patients
        - Total admissions
        - Average length of stay
        - Total hospital revenue
        - 30-day readmission rate
        - Patient satisfaction score
        """
        query = Admission.query
        
        # Apply filters
        if start_date:
            query = query.filter(Admission.admission_date >= start_date)
        if end_date:
            query = query.filter(Admission.admission_date <= end_date)
        if department_id:
            query = query.filter(Admission.department_id == department_id)
        
        admissions = query.all()
        
        # Total patients
        total_patients = Patient.query.count()
        
        # Total admissions
        total_admissions = len(admissions)
        
        # Average length of stay (for discharged patients)
        discharged_admissions = [a for a in admissions if a.discharge_date]
        if discharged_admissions:
            avg_length_of_stay = sum(
                (a.discharge_date - a.admission_date).days 
                for a in discharged_admissions
            ) / len(discharged_admissions)
        else:
            avg_length_of_stay = 0
        
        # Total hospital revenue
        revenue_query = Revenue.query
        if start_date:
            revenue_query = revenue_query.filter(Revenue.date >= start_date)
        if end_date:
            revenue_query = revenue_query.filter(Revenue.date <= end_date)
        if department_id:
            revenue_query = revenue_query.filter(Revenue.department_id == department_id)
        
        total_revenue = db.session.query(func.sum(Revenue.amount)).filter(
            db.and_(
                Revenue.date >= (start_date or datetime.min),
                Revenue.date <= (end_date or datetime.max)
            )
        )
        if department_id:
            total_revenue = total_revenue.filter(Revenue.department_id == department_id)
        total_revenue = total_revenue.scalar() or 0
        
        # 30-day readmission rate
        readmission_count = 0
        total_discharged = len(discharged_admissions)
        
        for admission in discharged_admissions:
            # Check if patient was readmitted within 30 days
            readmission = Admission.query.filter(
                and_(
                    Admission.patient_id == admission.patient_id,
                    Admission.admission_date > admission.discharge_date,
                    Admission.admission_date <= admission.discharge_date + timedelta(days=30),
                    Admission.id != admission.id
                )
            ).first()
            if readmission:
                readmission_count += 1
        
        readmission_rate = (readmission_count / total_discharged * 100) if total_discharged > 0 else 0
        
        # Patient satisfaction score
        feedback_query = PatientFeedback.query
        if start_date:
            feedback_query = feedback_query.filter(PatientFeedback.feedback_date >= start_date)
        if end_date:
            feedback_query = feedback_query.filter(PatientFeedback.feedback_date <= end_date)
        if department_id:
            feedback_query = feedback_query.filter(PatientFeedback.department_id == department_id)
        
        feedbacks = feedback_query.all()
        avg_satisfaction = sum(f.rating for f in feedbacks) / len(feedbacks) if feedbacks else 0
        
        return {
            'total_patients': total_patients,
            'total_admissions': total_admissions,
            'avg_length_of_stay': round(avg_length_of_stay, 2),
            'total_revenue': round(total_revenue, 2),
            'readmission_rate': round(readmission_rate, 2),
            'avg_satisfaction': round(avg_satisfaction, 2)
        }
    
    @staticmethod
    def get_admission_analysis(start_date=None, end_date=None, department_id=None):
        """
        Analyze hospital admissions over time by type:
        - Emergency, Elective (Scheduled), Urgent (Transfer)
        """
        query = Admission.query
        
        if start_date:
            query = query.filter(Admission.admission_date >= start_date)
        if end_date:
            query = query.filter(Admission.admission_date <= end_date)
        if department_id:
            query = query.filter(Admission.department_id == department_id)
        
        admissions = query.all()
        
        # Categorize by admission type
        emergency = len([a for a in admissions if a.admission_type == 'Emergency'])
        elective = len([a for a in admissions if a.admission_type == 'Scheduled'])
        urgent = len([a for a in admissions if a.admission_type == 'Transfer'])
        
        # Monthly admissions over time
        monthly_data = {}
        for admission in admissions:
            month_key = admission.admission_date.strftime('%Y-%m')
            if month_key not in monthly_data:
                monthly_data[month_key] = {'Emergency': 0, 'Scheduled': 0, 'Transfer': 0}
            monthly_data[month_key][admission.admission_type] += 1
        
        # Sort by month
        sorted_months = sorted(monthly_data.keys())
        monthly_chart = {
            'labels': sorted_months,
            'emergency': [monthly_data[m]['Emergency'] for m in sorted_months],
            'elective': [monthly_data[m]['Scheduled'] for m in sorted_months],
            'urgent': [monthly_data[m]['Transfer'] for m in sorted_months]
        }
        
        return {
            'by_type': {
                'Emergency': emergency,
                'Elective': elective,
                'Urgent': urgent
            },
            'monthly_trend': monthly_chart
        }
    
    @staticmethod
    def get_department_analysis(start_date=None, end_date=None):
        """
        Calculate department-wise patient admissions
        """
        query = db.session.query(
            Department.id,
            Department.name,
            func.count(Admission.id).label('admission_count')
        ).outerjoin(Admission, Department.id == Admission.department_id)
        
        if start_date:
            query = query.filter(Admission.admission_date >= start_date)
        if end_date:
            query = query.filter(Admission.admission_date <= end_date)
        
        departments = query.group_by(Department.id, Department.name).all()
        
        return {
            'labels': [d.name for d in departments],
            'counts': [d.admission_count for d in departments]
        }
    
    @staticmethod
    def get_revenue_analysis(start_date=None, end_date=None, department_id=None):
        """
        Analyze monthly hospital revenue and identify trends
        """
        query = Revenue.query
        
        if start_date:
            query = query.filter(Revenue.date >= start_date)
        if end_date:
            query = query.filter(Revenue.date <= end_date)
        if department_id:
            query = query.filter(Revenue.department_id == department_id)
        
        revenues = query.all()
        
        # Monthly revenue
        monthly_revenue = {}
        for revenue in revenues:
            month_key = revenue.date.strftime('%Y-%m')
            if month_key not in monthly_revenue:
                monthly_revenue[month_key] = 0
            monthly_revenue[month_key] += revenue.amount
        
        sorted_months = sorted(monthly_revenue.keys())
        
        # Revenue by category
        category_revenue = {}
        for revenue in revenues:
            if revenue.category not in category_revenue:
                category_revenue[revenue.category] = 0
            category_revenue[revenue.category] += revenue.amount
        
        return {
            'monthly': {
                'labels': sorted_months,
                'amounts': [monthly_revenue[m] for m in sorted_months]
            },
            'by_category': {
                'labels': list(category_revenue.keys()),
                'amounts': list(category_revenue.values())
            }
        }
    
    @staticmethod
    def get_patient_demographics():
        """
        Group patients by age categories
        """
        patients = Patient.query.all()
        today = datetime.now().date()
        
        age_groups = {
            '0-18': 0,
            '19-35': 0,
            '36-50': 0,
            '51-65': 0,
            '65+': 0
        }
        
        gender_distribution = {'Male': 0, 'Female': 0}
        
        for patient in patients:
            age = (today - patient.date_of_birth).days // 365
            
            if age <= 18:
                age_groups['0-18'] += 1
            elif age <= 35:
                age_groups['19-35'] += 1
            elif age <= 50:
                age_groups['36-50'] += 1
            elif age <= 65:
                age_groups['51-65'] += 1
            else:
                age_groups['65+'] += 1
            
            if patient.gender in gender_distribution:
                gender_distribution[patient.gender] += 1
        
        return {
            'age_groups': {
                'labels': list(age_groups.keys()),
                'counts': list(age_groups.values())
            },
            'gender': {
                'labels': list(gender_distribution.keys()),
                'counts': list(gender_distribution.values())
            }
        }
    
    @staticmethod
    def get_patient_outcomes(start_date=None, end_date=None, department_id=None):
        """
        Analyze patient outcomes: Recovered, Discharged, Transferred, Deceased
        """
        query = Admission.query
        
        if start_date:
            query = query.filter(Admission.admission_date >= start_date)
        if end_date:
            query = query.filter(Admission.admission_date <= end_date)
        if department_id:
            query = query.filter(Admission.department_id == department_id)
        
        admissions = query.all()
        
        outcomes = {
            'Active': 0,
            'Discharged': 0,
            'Transferred': 0
        }
        
        for admission in admissions:
            if admission.status in outcomes:
                outcomes[admission.status] += 1
        
        return {
            'labels': list(outcomes.keys()),
            'counts': list(outcomes.values())
        }
    
    @staticmethod
    def get_diagnosis_analysis(start_date=None, end_date=None, department_id=None):
        """
        Identify and display the most common diagnoses and their frequency
        """
        query = db.session.query(
            Diagnosis.diagnosis_name,
            func.count(Diagnosis.id).label('count')
        )
        
        if start_date:
            query = query.filter(Diagnosis.diagnosis_date >= start_date)
        if end_date:
            query = query.filter(Diagnosis.diagnosis_date <= end_date)
        
        # Join with admission for department filter
        if department_id:
            query = query.join(Admission, Diagnosis.admission_id == Admission.id)
            query = query.filter(Admission.department_id == department_id)
        
        diagnoses = query.group_by(Diagnosis.diagnosis_name).order_by(
            func.count(Diagnosis.id).desc()
        ).limit(10).all()
        
        return {
            'labels': [d.diagnosis_name for d in diagnoses],
            'counts': [d.count for d in diagnoses]
        }
    
    @staticmethod
    def get_readmission_analysis(start_date=None, end_date=None):
        """
        Identify patients readmitted within 30 days of previous discharge
        """
        query = Admission.query.filter(Admission.discharge_date.isnot(None))
        
        if start_date:
            query = query.filter(Admission.discharge_date >= start_date)
        if end_date:
            query = query.filter(Admission.discharge_date <= end_date)
        
        discharged = query.all()
        
        readmitted_patients = []
        
        for admission in discharged:
            # Check for readmission within 30 days
            readmission = Admission.query.filter(
                and_(
                    Admission.patient_id == admission.patient_id,
                    Admission.admission_date > admission.discharge_date,
                    Admission.admission_date <= admission.discharge_date + timedelta(days=30),
                    Admission.id != admission.id
                )
            ).first()
            
            if readmission:
                readmitted_patients.append({
                    'patient_id': admission.patient_id,
                    'patient_name': f"{admission.patient.first_name} {admission.patient.last_name}",
                    'discharge_date': admission.discharge_date.strftime('%Y-%m-%d'),
                    'readmission_date': readmission.admission_date.strftime('%Y-%m-%d'),
                    'days_between': (readmission.admission_date - admission.discharge_date).days,
                    'reason': admission.primary_diagnosis or 'N/A'
                })
        
        return readmitted_patients
    
    @staticmethod
    def get_patient_satisfaction(start_date=None, end_date=None, department_id=None):
        """
        Calculate average satisfaction ratings and analyze feedback
        """
        query = PatientFeedback.query
        
        if start_date:
            query = query.filter(PatientFeedback.feedback_date >= start_date)
        if end_date:
            query = query.filter(PatientFeedback.feedback_date <= end_date)
        if department_id:
            query = query.filter(PatientFeedback.department_id == department_id)
        
        feedbacks = query.all()
        
        # Overall average
        avg_rating = sum(f.rating for f in feedbacks) / len(feedbacks) if feedbacks else 0
        
        # Rating distribution
        rating_distribution = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
        for f in feedbacks:
            rating_distribution[f.rating] += 1
        
        # By category
        category_ratings = {}
        for f in feedbacks:
            category = f.category or 'Other'
            if category not in category_ratings:
                category_ratings[category] = {'total': 0, 'count': 0}
            category_ratings[category]['total'] += f.rating
            category_ratings[category]['count'] += 1
        
        category_avg = {
            cat: round(data['total'] / data['count'], 2)
            for cat, data in category_ratings.items()
        }
        
        return {
            'average_rating': round(avg_rating, 2),
            'rating_distribution': {
                'labels': list(rating_distribution.keys()),
                'counts': list(rating_distribution.values())
            },
            'by_category': {
                'labels': list(category_avg.keys()),
                'ratings': list(category_avg.values())
            }
        }
    
    @staticmethod
    def get_recent_admissions(limit=10):
        """
        Display recently admitted patients with details
        """
        admissions = Admission.query.order_by(
            Admission.admission_date.desc()
        ).limit(limit).all()
        
        return [{
            'patient_id': a.patient_id,
            'patient_name': f"{a.patient.first_name} {a.patient.last_name}",
            'department': a.department.name,
            'admission_date': a.admission_date.strftime('%Y-%m-%d'),
            'admission_type': a.admission_type,
            'status': a.status,
            'room': f"{a.room_number}-{a.bed_number}" if a.room_number else 'N/A'
        } for a in admissions]
