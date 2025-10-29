# Base class for all users (Inheritance)
class User:
    """Base class for Patient, Doctor, and Staff."""
    def __init__(self, user_id, name, contact):
        self._id = user_id # Protected attribute
        self._name = name
        self._contact = contact
        self._is_active = True
        
    # Getter methods (Public)
    def get_id(self):
        return self._id
    
    def get_name(self):
        return self._name

    def get_contact(self):
        return self._contact
        
    # Setter methods (Public)
    def set_contact(self, new_contact):
        self._contact = new_contact

    def __str__(self):
        return f"User ID: {self._id}, Name: {self._name}"
    
    def display(self):
        print(str(self))

# Inheritance: Patient is a User
class Patient(User):
    """Manages patient-specific details and functions."""
    def __init__(self, patient_id, name, dob, phone, address, insurance_id, allergies, medical_history=""):
        super().__init__(patient_id, name, phone)
        self._dob = dob
        self._address = address
        self._insurance_id = insurance_id
        self._allergies = allergies
        self._medical_history = medical_history
        self._upcoming_appointments = []

    # Getters
    def get_dob(self):
        return self._dob
    def get_insurance_id(self):
        return self._insurance_id
    def get_allergies(self):
        return self._allergies
        
    # Setters
    def update_profile(self, **kwargs):
        if 'name' in kwargs: self._name = kwargs['name']
        if 'phone' in kwargs: self._contact = kwargs['phone']
        if 'address' in kwargs: self._address = kwargs['address']
        if 'insurance_id' in kwargs: self._insurance_id = kwargs['insurance_id']
        if 'allergies' in kwargs: self._allergies = kwargs['allergies']
        
    def add_to_history(self, summary):
        self._medical_history += f"\n- {summary}"
    
    def view_upcoming_appointments(self, clinic):
        # Placeholder for clinic logic
        return []

    def __str__(self):
        return f"Patient({self._id}, {self._name}, DOB: {self._dob}, Allergies: {self._allergies})"

# Inheritance: Doctor is a User
class Doctor(User):
    """Manages doctor-specific details and availability."""
    def __init__(self, doctor_id, name, contact, specialty, qualifications, working_hours):
        super().__init__(doctor_id, name, contact)
        self._specialty = specialty
        self._qualifications = qualifications
        self._working_hours = working_hours 

    # Getters
    def get_specialty(self):
        return self._specialty
    
    def get_qualifications(self):
        return self._qualifications
    
    def get_working_hours(self):
        return self._working_hours
        
    # Setters
    def update_schedule(self, date, hours):
        self._working_hours[date] = hours

    def __str__(self):
        return f"Doctor({self._id}, {self._name}, Specialty: {self._specialty}, Q: {self._qualifications})"

# Inheritance: Staff is a User
class Staff(User):
    """Manages staff-specific details (e.g., reception, administrative)."""
    def __init__(self, staff_id, name, contact, role):
        super().__init__(staff_id, name, contact)
        self._role = role
    
    # Getters
    def get_role(self):
        return self._role

    def __str__(self):
        return f"Staff({self._id}, {self._name}, Role: {self._role})"