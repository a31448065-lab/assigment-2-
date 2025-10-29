from users import Doctor, Patient, Staff
from records import Appointment, MedicalRecord

# Composition: Clinic is composed of Departments
class Department:
    """Represents a department within the clinic."""
    def __init__(self, name, operating_hours):
        self._name = name # Public attribute
        self._operating_hours = operating_hours # Public attribute

    # Getter methods
    def get_name(self):
        return self._name
    
    def get_operating_hours(self):
        return self._operating_hours

    def __str__(self):
        return f"Department: {self._name}, Hours: {self._operating_hours}"
    
    def display(self):
        print(str(self))

# Aggregation: Clinic aggregates Departments, Users, and Appointments
class Clinic:
    """Manages all core clinic information and operations."""
    def __init__(self, name, address, contact, email, website):
        self.name = name
        self.address = address
        self.contact = contact
        self.email = email
        self.website = website
        
        self._departments = {}
        self._patients = {}
        self._doctors = {}
        self._staff = {}
        self._appointments = {}
        self._last_patient_id = 0
        self._last_doctor_id = 0
        self._last_staff_id = 0
        self._last_appt_id = 0

    # Clinic Information Management
    def add_department(self, name, hours):
        if name not in self._departments:
            dept = Department(name, hours)
            self._departments[name] = dept
            return dept
        return None

    def get_clinic_info(self):
        info = {
            "name": self.name,
            "address": self.address,
            "contact": self.contact,
            "email": self.email,
            "website": self.website,
            "departments": [d.get_name() for d in self._departments.values()]
        }
        return info

    def update_clinic_info(self, **kwargs):
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
        return self.get_clinic_info()

    # User Management (Patient, Doctor, Staff)
    def register_patient(self, name, dob, phone, address, insurance_id, allergies):
        self._last_patient_id += 1
        patient_id = f"P{self._last_patient_id:04d}"
        new_patient = Patient(patient_id, name, dob, phone, address, insurance_id, allergies)
        self._patients[patient_id] = new_patient
        return new_patient

    def register_doctor(self, name, specialty, qualifications, working_hours, contact):
        self._last_doctor_id += 1
        doctor_id = f"D{self._last_doctor_id:04d}"
        new_doctor = Doctor(doctor_id, name, contact, specialty, qualifications, working_hours)
        self._doctors[doctor_id] = new_doctor
        return new_doctor
    
    def get_patient(self, patient_id):
        return self._patients.get(patient_id)
    
    def get_doctor(self, doctor_id):
        return self._doctors.get(doctor_id)

    # Appointment Scheduling
    def search_available_slots(self, date, specialty=None, doctor_id=None):
        """Finds available slots based on date, specialty, or doctor."""
        available_slots = []
        target_doctors = []
        
        if doctor_id and doctor_id in self._doctors:
            target_doctors.append(self._doctors[doctor_id])
        elif specialty:
            target_doctors = [d for d in self._doctors.values() if d.get_specialty() == specialty]
        else:
            target_doctors = list(self._doctors.values())
        
        for doctor in target_doctors:
            working_hours = doctor.get_working_hours()
            if date in working_hours:
                for hour in working_hours[date]:
                    slot_id = f"{doctor.get_id()}_{date}_{hour}"
                    if not any(a.get_doctor_id() == doctor.get_id() and a.get_date() == date and a.get_time() == hour and a.get_status() == 'BOOKED' for a in self._appointments.values()):
                         available_slots.append({'slot_id': slot_id, 'date': date, 'time': hour, 'doctor_id': doctor.get_id(), 'doctor_name': doctor.get_name(), 'specialty': doctor.get_specialty()})
        return available_slots

    def book_appointment(self, patient_id, doctor_id, date, time):
        """Books an appointment if the slot is available and user exists."""
        if patient_id not in self._patients: return "Error: Patient not found."
        if doctor_id not in self._doctors: return "Error: Doctor not found."
            
        is_available = True
        for appt in self._appointments.values():
            if appt.get_doctor_id() == doctor_id and appt.get_date() == date and appt.get_time() == time and appt.get_status() == 'BOOKED':
                is_available = False
                break
        
        if not is_available: return "Error: Slot already booked or unavailable."

        self._last_appt_id += 1
        appt_id = f"A{self._last_appt_id:05d}"
        
        new_appointment = Appointment(appt_id, patient_id, doctor_id, date, time)
        self._appointments[appt_id] = new_appointment
        return new_appointment

    def reschedule_appointment(self, appt_id, new_date, new_time):
        appt = self._appointments.get(appt_id)
        if appt and appt.get_status() == 'BOOKED':
            appt.reschedule(new_date, new_time)
            return appt
        return "Error: Appointment not found or cannot be rescheduled."

    def cancel_appointment(self, appt_id):
        appt = self._appointments.get(appt_id)
        if appt and appt.get_status() == 'BOOKED':
            appt.cancel()
            return f"Appointment {appt_id} successfully cancelled."
        return "Error: Appointment not found or already cancelled/completed."

    def get_appointment(self, appt_id):
        return self._appointments.get(appt_id)

    def display(self):
        print(f"\n--- {self.name} Clinic Profile ---")
        print(f"Address: {self.address} | Contact: {self.contact}")
        print(f"Departments: {', '.join(d.get_name() for d in self._departments.values())}")

    def __str__(self):
        return f"Clinic({self.name}, {len(self._patients)} Patients, {len(self._doctors)} Doctors)"