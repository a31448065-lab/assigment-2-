from billing import Invoice
from datetime import datetime

# Association: Prescription, LabOrder, and Invoice are associated with MedicalRecord
class Prescription:
    """Represents a prescription issued by a doctor."""
    def __init__(self, drug_name, dosage, directions):
        self._drug_name = drug_name
        self._dosage = dosage
        self._directions = directions
        self._status = "SENT_TO_PHARMACY"

    def get_details(self):
        return {"drug": self._drug_name, "dosage": self._dosage, "directions": self._directions}
    
    def get_status(self):
        return self._status

    def __str__(self):
        return f"Prescription: {self._drug_name} ({self._dosage}, Status: {self._status})"
    
    def display(self):
        print(str(self))

class LabOrder:
    """Represents a lab test order and its results."""
    def __init__(self, test_name, ordered_by_doctor_id):
        self._test_name = test_name
        self._doctor_id = ordered_by_doctor_id
        self._order_date = datetime.now().strftime("%Y-%m-%d")
        self._status = "ORDERED"
        self._results = None

    def get_status(self):
        return self._status
        
    def get_test_name(self):
        return self._test_name

    def upload_results(self, results_data):
        """Updates the status and stores the results."""
        self._results = results_data
        self._status = "COMPLETED"

    def get_details(self):
        return {"test_name": self._test_name, "status": self._status, "results": self._results}

    def __str__(self):
        return f"Lab Order: {self._test_name} (Status: {self._status})"
    
    def display(self):
        print(str(self))

# Composition: Appointment composes a MedicalRecord
class MedicalRecord:
    """Stores all clinical data for a single patient visit (EMR)."""
    def __init__(self, appt_id):
        self._appt_id = appt_id
        self._visit_notes = ""
        self._diagnosis = ""
        self._vitals = {}
        self._prescriptions = []
        self._lab_orders = []
        self._attachments = []

    # Record EMR Data
    def record_vitals(self, **vitals):
        self._vitals.update(vitals)
        
    def add_visit_notes_and_diagnosis(self, notes, diagnosis):
        self._visit_notes = notes
        self._diagnosis = diagnosis
        
    def generate_prescription(self, drug_name, dosage, directions):
        new_rx = Prescription(drug_name, dosage, directions)
        self._prescriptions.append(new_rx)
        return new_rx
        
    def order_lab_test(self, test_name, doctor_id):
        new_order = LabOrder(test_name, doctor_id)
        self._lab_orders.append(new_order)
        return new_order
        
    # Getters
    def get_summary(self):
        return {
            "appointment_id": self._appt_id,
            "diagnosis": self._diagnosis,
            "vitals": self._vitals,
            "prescriptions_count": len(self._prescriptions),
            "lab_orders_count": len(self._lab_orders),
            "visit_notes": self._visit_notes
        }

    def get_lab_order(self, test_name):
        return next((lo for lo in self._lab_orders if lo.get_test_name() == test_name), None)

    def __str__(self):
        return f"MedicalRecord for Appt {self._appt_id}: Diagnosis - {self._diagnosis}, Vitals - {self._vitals}"
    
    def display(self):
        print(str(self))

# Aggregation: Appointment aggregates Patient and Doctor IDs
class Appointment:
    """Manages appointment details and links to the MedicalRecord."""
    def __init__(self, appt_id, patient_id, doctor_id, date, time):
        self._id = appt_id
        self._patient_id = patient_id
        self._doctor_id = doctor_id
        self._date = date
        self._time = time
        self._status = "BOOKED" # BOOKED, CANCELLED, COMPLETED
        # Composition: MedicalRecord is created when appointment is booked
        self._medical_record = MedicalRecord(appt_id)
        self._invoice = None

    # Getters
    def get_id(self):
        return self._id
    def get_patient_id(self):
        return self._patient_id
    def get_doctor_id(self):
        return self._doctor_id
    def get_date(self):
        return self._date
    def get_time(self):
        return self._time
    def get_status(self):
        return self._status
    def get_medical_record(self):
        return self._medical_record
    def get_invoice(self):
        return self._invoice
        
    # Setters/Actions
    def reschedule(self, new_date, new_time):
        self._date = new_date
        self._time = new_time
        
    def cancel(self):
        self._status = "CANCELLED"
        
    def complete_visit(self):
        self._status = "COMPLETED"
        
    def link_invoice(self, invoice):
        self._invoice = invoice

    def __str__(self):
        return f"Appointment({self._id}, Patient: {self._patient_id}, Doctor: {self._doctor_id}, Date: {self._date}, Status: {self._status})"
    
    def display(self):
        print(str(self))